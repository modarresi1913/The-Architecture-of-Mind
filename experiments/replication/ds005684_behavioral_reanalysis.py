#!/usr/bin/env python3
"""Candidate reconstruction of ds005684 behavioral color-pair geometry.

Uses only standard-library Python. It does not silently identify its candidate
estimands with BZ-248/BZ-257; it reports multiple aggregation choices and
preserves the exact inclusion rules and sample sizes for comparison.

Run:
  python ds005684_behavioral_reanalysis.py /path/to/ds005684 --out results.json
"""
from __future__ import annotations
import argparse, csv, json, math, random, re
from collections import defaultdict
from pathlib import Path

VALID_RATINGS = {-4, -3, -2, -1, 1, 2, 3, 4}
# -4 (most dissimilar) -> 7; +4 (most similar) -> 0.
DISSIMILARITY = {-4: 7, -3: 6, -2: 5, -1: 4, 1: 3, 2: 2, 3: 1, 4: 0}
FILE_RE = re.compile(r"sub-(\d+)/ses-(\d+)/func/.*_events\.tsv$")


def pearson(x, y):
    n = len(x)
    if n != len(y) or n < 3: return None
    mx, my = sum(x)/n, sum(y)/n
    dx, dy = [v-mx for v in x], [v-my for v in y]
    den = math.sqrt(sum(v*v for v in dx) * sum(v*v for v in dy))
    return sum(a*b for a,b in zip(dx,dy))/den if den else None


def ranks(values):
    order = sorted(range(len(values)), key=lambda i: values[i])
    out = [0.0]*len(values)
    i = 0
    while i < len(order):
        j = i+1
        while j < len(order) and values[order[j]] == values[order[i]]:
            j += 1
        rank = ((i+1)+j)/2.0
        for k in range(i,j): out[order[k]] = rank
        i = j
    return out


def spearman(x, y):
    return pearson(ranks(x), ranks(y))


def mean(xs):
    return sum(xs)/len(xs) if xs else None


def percentile(xs, p):
    if not xs: return None
    ys = sorted(xs)
    pos = (len(ys)-1)*p
    lo = int(math.floor(pos)); hi = int(math.ceil(pos))
    if lo == hi: return ys[lo]
    return ys[lo] + (ys[hi]-ys[lo])*(pos-lo)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("dataset_root", type=Path)
    ap.add_argument("--out", type=Path, default=Path("ds005684-behavioral-reanalysis.json"))
    ap.add_argument("--bootstrap", type=int, default=10000)
    ap.add_argument("--seed", type=int, default=20261212)
    args = ap.parse_args()
    root = args.dataset_root.resolve()
    files = sorted(root.glob("sub-*/ses-*/func/*_events.tsv"))
    if len(files) != 140:
        raise SystemExit(f"Expected 140 events TSV files, found {len(files)}")

    # participant -> half -> pair -> list of dissimilarity scores
    subj = defaultdict(lambda: {1: defaultdict(list), 2: defaultdict(list), 0: defaultdict(list)})
    counts = defaultdict(int)
    issues = []
    for path in files:
        m = FILE_RE.search(path.relative_to(root).as_posix())
        if not m: continue
        participant, session = m.group(1), int(m.group(2))
        half = 1 if session <= 2 else 2
        with path.open(newline="", encoding="utf-8-sig") as f:
            rows = list(csv.DictReader(f, delimiter="\t"))
        trials = []
        for i in range(0, len(rows)-1, 2):
            stim, ev = rows[i], rows[i+1]
            if stim.get("timing_type") != "Stim" or ev.get("timing_type") != "Eval":
                issues.append({"file": str(path.relative_to(root)), "row": i+1, "issue": "pair_order"})
            if any(stim.get(k) != ev.get(k) for k in ("color_type","report_type","score_eval")):
                issues.append({"file": str(path.relative_to(root)), "row": i+1, "issue": "pair_mismatch"})
            trials.append({
                "color": int(ev["color_type"]),
                "report": ev["report_type"],
                "score": int(float(ev["score_eval"])),
            })
        if len(trials) != 81:
            issues.append({"file": str(path.relative_to(root)), "issue": "unexpected_trial_count", "n": len(trials)})
        # Current trial compares its color with the previous trial's color.
        # The paper omits the first trial in every run.
        for idx in range(1, len(trials)):
            prev, cur = trials[idx-1], trials[idx]
            counts["transitions_after_first"] += 1
            if cur["report"] != "Report":
                counts["no_report_trials"] += 1
                continue
            counts["report_trials"] += 1
            score = cur["score"]
            if score not in VALID_RATINGS:
                counts["invalid_report_trials"] += 1
                continue
            counts["valid_report_trials"] += 1
            a, b = prev["color"], cur["color"]
            if a == b:
                counts["diagonal_transitions_included"] += 1
            pair = tuple(sorted((a,b)))
            d = DISSIMILARITY[score]
            subj[participant][0][pair].append(d)
            subj[participant][half][pair].append(d)

    participants = sorted(subj)
    all_pairs = [(a,b) for a in range(1,10) for b in range(a,10)]
    hue = {c: (c-1)*40 for c in range(1,10)}
    hue_distance = {p: min(abs(hue[p[0]]-hue[p[1]]),360-abs(hue[p[0]]-hue[p[1]])) for p in all_pairs}
    hue_linear_distance = {p: abs(hue[p[0]]-hue[p[1]]) for p in all_pairs}
    offdiag_pairs = [(a,b) for a in range(1,10) for b in range(a+1,10)]

    def pair_means(vals):
        return {p: mean(v) for p,v in vals.items() if v}
    individual = {}
    split = {}
    subject_pair_means = {}
    for sid in participants:
        av = pair_means(subj[sid][0])
        subject_pair_means[sid] = av
        common = [p for p in all_pairs if p in av]
        x = [hue_distance[p] for p in common]
        y = [av[p] for p in common]
        individual[sid] = {"n_pairs":len(common),"pearson":pearson(x,y),"spearman":spearman(x,y)}
        h1, h2 = pair_means(subj[sid][1]), pair_means(subj[sid][2])
        shared = [p for p in all_pairs if p in h1 and p in h2]
        split[sid] = {"n_shared_pairs":len(shared),"pearson":pearson([h1[p] for p in shared],[h2[p] for p in shared]),
                      "spearman":spearman([h1[p] for p in shared],[h2[p] for p in shared])}

    individual_offdiag = {}
    split_offdiag = {}
    for sid in participants:
        av = subject_pair_means[sid]
        shared = [p for p in offdiag_pairs if p in av]
        individual_offdiag[sid] = {"n_pairs":len(shared),
            "pearson":pearson([hue_distance[p] for p in shared],[av[p] for p in shared]),
            "spearman":spearman([hue_distance[p] for p in shared],[av[p] for p in shared])}
        h1, h2 = pair_means(subj[sid][1]), pair_means(subj[sid][2])
        common = [p for p in offdiag_pairs if p in h1 and p in h2]
        split_offdiag[sid] = {"n_shared_pairs":len(common),
            "pearson":pearson([h1[p] for p in common],[h2[p] for p in common]),
            "spearman":spearman([h1[p] for p in common],[h2[p] for p in common])}

    # Candidate A: pooled trial-weighted pair means.
    pooled = defaultdict(list)
    for sid in participants:
        for p, vals in subj[sid][0].items(): pooled[p].extend(vals)
    pooled_means = pair_means(pooled)
    pooled_pairs = [p for p in all_pairs if p in pooled_means]
    pooled_x = [hue_distance[p] for p in pooled_pairs]
    pooled_y = [pooled_means[p] for p in pooled_pairs]
    pooled_off = [p for p in offdiag_pairs if p in pooled_means]
    pooled_off_x = [hue_distance[p] for p in pooled_off]
    pooled_off_y = [pooled_means[p] for p in pooled_off]
    pooled_off_linear_x = [hue_linear_distance[p] for p in pooled_off]

    # Candidate B: equal participant weighting after each participant's pair mean.
    equal_means = {}
    for p in all_pairs:
        vals = [subject_pair_means[sid][p] for sid in participants if p in subject_pair_means[sid]]
        if vals: equal_means[p] = mean(vals)
    equal_pairs = [p for p in all_pairs if p in equal_means]
    equal_x = [hue_distance[p] for p in equal_pairs]
    equal_y = [equal_means[p] for p in equal_pairs]
    equal_off = [p for p in offdiag_pairs if p in equal_means]
    equal_off_x = [hue_distance[p] for p in equal_off]
    equal_off_y = [equal_means[p] for p in equal_off]
    equal_off_linear_x = [hue_linear_distance[p] for p in equal_off]

    # Participant bootstrap of Candidate B, resampling people (not trials).
    rng = random.Random(args.seed)
    boot = []
    boot_offdiag = []
    for _ in range(args.bootstrap):
        sample = [rng.choice(participants) for _ in participants]
        vals_by_pair = {}
        for p in all_pairs:
            vals = [subject_pair_means[sid][p] for sid in sample if p in subject_pair_means[sid]]
            if vals: vals_by_pair[p] = mean(vals)
        pp = [p for p in all_pairs if p in vals_by_pair]
        if len(pp) >= 3:
            boot.append(spearman([hue_distance[p] for p in pp],[vals_by_pair[p] for p in pp]))
        pp_off = [p for p in offdiag_pairs if p in vals_by_pair]
        if len(pp_off) >= 3:
            boot_offdiag.append(spearman([hue_distance[p] for p in pp_off],[vals_by_pair[p] for p in pp_off]))

    result = {
        "dataset_doi":"10.18112/openneuro.ds005684.v1.0.1",
        "files":len(files), "participants":len(participants),
        "trials_after_first":counts["transitions_after_first"],
        "report_trials":counts["report_trials"],
        "valid_report_trials":counts["valid_report_trials"],
        "invalid_report_trials":counts["invalid_report_trials"],
        "no_report_trials":counts["no_report_trials"],
        "diagonal_transitions_included":counts["diagonal_transitions_included"],
        "valid_rating_mapping":{str(k):v for k,v in DISSIMILARITY.items()},
        "hue_distance":"circular HSV hue distance in degrees: min(|Δh|,360-|Δh|); hues 0,40,...,320",
        "candidate_group_correlations":{
            "pooled_trial_weighted":{"n_pairs":len(pooled_pairs),"pearson":pearson(pooled_x,pooled_y),"spearman":spearman(pooled_x,pooled_y)},
            "equal_participant_weighted":{"n_pairs":len(equal_pairs),"pearson":pearson(equal_x,equal_y),"spearman":spearman(equal_x,equal_y)},
            "pooled_trial_weighted_off_diagonal_36":{"n_pairs":len(pooled_off),"pearson":pearson(pooled_off_x,pooled_off_y),"spearman":spearman(pooled_off_x,pooled_off_y)},
            "equal_participant_weighted_off_diagonal_36":{"n_pairs":len(equal_off),"pearson":pearson(equal_off_x,equal_off_y),"spearman":spearman(equal_off_x,equal_off_y)},
            "pooled_off_diagonal_linear_hue":{"n_pairs":len(pooled_off),"pearson":pearson(pooled_off_linear_x,pooled_off_y),"spearman":spearman(pooled_off_linear_x,pooled_off_y)},
            "equal_off_diagonal_linear_hue":{"n_pairs":len(equal_off),"pearson":pearson(equal_off_linear_x,equal_off_y),"spearman":spearman(equal_off_linear_x,equal_off_y)}
        },
        "mean_individual_correlations":{
            "n_participants":len(participants),
            "mean_pearson":mean([v["pearson"] for v in individual.values() if v["pearson"] is not None]),
            "mean_spearman":mean([v["spearman"] for v in individual.values() if v["spearman"] is not None]),
            "pair_count_distribution":dict(sorted({n:sum(1 for v in individual.values() if v["n_pairs"]==n) for n in set(v["n_pairs"] for v in individual.values())}.items())),
            "off_diagonal_36_mean_pearson":mean([v["pearson"] for v in individual_offdiag.values() if v["pearson"] is not None]),
            "off_diagonal_36_mean_spearman":mean([v["spearman"] for v in individual_offdiag.values() if v["spearman"] is not None])
        },
        "split_half_runs_1_2_vs_3_4":{
            "mean_pearson":mean([v["pearson"] for v in split.values() if v["pearson"] is not None]),
            "mean_spearman":mean([v["spearman"] for v in split.values() if v["spearman"] is not None]),
            "mean_shared_pairs":mean([v["n_shared_pairs"] for v in split.values()]),
            "off_diagonal_36_mean_pearson":mean([v["pearson"] for v in split_offdiag.values() if v["pearson"] is not None]),
            "off_diagonal_36_mean_spearman":mean([v["spearman"] for v in split_offdiag.values() if v["spearman"] is not None]),
            "off_diagonal_36_mean_shared_pairs":mean([v["n_shared_pairs"] for v in split_offdiag.values()])
        },
        "participant_bootstrap_equal_weighted_group_spearman":{
            "seed":args.seed,"resamples_requested":args.bootstrap,"successful_resamples":len(boot),
            "ci_2_5":percentile(boot,0.025),"ci_97_5":percentile(boot,0.975)
        },
        "participant_bootstrap_off_diagonal_36_spearman":{
            "seed":args.seed,"resamples_requested":args.bootstrap,"successful_resamples":len(boot_offdiag),
            "ci_2_5":percentile(boot_offdiag,0.025),"ci_97_5":percentile(boot_offdiag,0.975)
        },
        "issues":issues,
        "interpretation_limits":[
            "This is a candidate reconstruction from the published task description and event schema; it is not claimed to be the original BZ-248/BZ-257 code.",
            "The exact original aggregation/weighting estimand is not preserved. Both trial-weighted and participant-weighted group estimates are reported.",
            "The score file indicates submitted ratings but does not expose exact button-click timestamps.",
            "These behavioral correlations test response geometry against a stimulus hue baseline; they do not establish phenomenal geometry or a physical-to-phenomenal bridge."
        ]
    }
    args.out.parent.mkdir(parents=True,exist_ok=True)
    args.out.write_text(json.dumps(result,indent=2,sort_keys=True)+"\n",encoding="utf-8")
    print(json.dumps(result,indent=2,sort_keys=True))
    return 0 if not issues and len(participants)==35 and counts["transitions_after_first"]==11200 else 2


if __name__ == "__main__":
    raise SystemExit(main())
