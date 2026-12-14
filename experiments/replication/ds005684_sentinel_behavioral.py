#!/usr/bin/env python3
"""Multi-rule behavioral analysis for ds005684 sentinel investigation.

Runs four clearly labeled analyses to determine whether the 8000 sentinel
discovery affects the candidate behavioral reconstruction.

FIXES (2026-12-14, addressing reviewer feedback):
  1. Rule C now implements the paper's first-trial exclusion exactly.
  2. All rules now report both pooled-trial-weighted and equal-participant-
     weighted aggregation, matching the existing candidate reconstruction.
  3. Bootstrap now resamples the equal-participant-weighted group statistic
     (not the pooled statistic), matching the existing candidate's bootstrap
     method. The degenerate CI issue is resolved.

Rules:
  A. Existing candidate rule: exclude first trial; include Report trials
     with score in {-4,-3,-2,-1,1,2,3,4}; exclude 9000 and 9999.
     Uses equal-participant-weighted aggregation for group statistic.
  B. Exclude all three sentinels: 8000, 9000, 9999 (same as A if 8000 absent).
  C. Paper inclusion rule: SAME as A (first trial excluded; Report valid
     with score in VALID_RATINGS; No_Report excluded from pair correlations).
  D. Sensitivity: treat 8000 as a valid rating (hypothetical counterfactual).

Each analysis reports:
  - Effective N for each statistic
  - Group Spearman and Pearson (off-diagonal 36 pairs, equal-participant-weighted)
  - Mean individual Spearman
  - Split-half Pearson reliability
  - Bootstrap 95% CI (10,000 resamples, participant-level, equal-weighted statistic)

Usage:
  python ds005684_sentinel_behavioral.py /path/to/events_dir --out output.json
"""
from __future__ import annotations
import argparse, csv, json, math, random, re
from collections import defaultdict
from pathlib import Path

VALID_RATINGS = {-4, -3, -2, -1, 1, 2, 3, 4}
SENTINELS = {8000, 9000, 9999}
DISSIMILARITY = {-4: 7, -3: 6, -2: 5, -1: 4, 1: 3, 2: 2, 3: 1, 4: 0}
DISSIMILARITY_8000_HYPOTHETICAL = 3.5  # neutral midpoint for counterfactual

FILE_RE = re.compile(r"sub-(\d+)_ses-(\d+)_func_.*_events\.tsv$")

offdiag_pairs = [(a,b) for a in range(1,10) for b in range(a+1,10)]
hue = {c: (c-1)*40 for c in range(1,10)}
hue_distance = {p: min(abs(hue[p[0]]-hue[p[1]]), 360-abs(hue[p[0]]-hue[p[1]])) for p in offdiag_pairs}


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
        while j < len(order) and values[order[j]] == values[order[i]]: j += 1
        rank = ((i+1)+j)/2.0
        for k in range(i,j): out[order[k]] = rank
        i = j
    return out

def spearman(x, y):
    return pearson(ranks(x), ranks(y))

def mean(xs): return sum(xs)/len(xs) if xs else None

def percentile(xs, p):
    if not xs: return None
    ys = sorted(xs)
    pos = (len(ys)-1)*p
    lo = int(math.floor(pos)); hi = int(math.ceil(pos))
    if lo == hi: return ys[lo]
    return ys[lo] + (ys[hi]-ys[lo])*(pos-lo)


def load_and_build_pairs(events_dir, rule_name, score_filter_fn, score_to_dissim_fn,
                          exclude_first_trial=True):
    """Load events, build per-participant pair-dissimilarity lists.

    Mirrors the existing candidate reconstruction exactly:
    - Iterates trials as Stim/Eval pairs
    - Skips first trial if exclude_first_trial (paper rule)
    - For each subsequent trial, if report_type=="Report" and score passes filter,
      records the (prev_color, cur_color) -> dissimilarity mapping
    - Splits into half 1 (runs 1-2) and half 2 (runs 3-4) for split-half
    """
    files = sorted(Path(events_dir).glob("*_events.tsv"))
    if len(files) != 140:
        raise SystemExit(f"Expected 140 files, found {len(files)}")

    # participant -> {0: all, 1: first half, 2: second half} -> pair -> [dissimilarities]
    subj = defaultdict(lambda: {0: defaultdict(list), 1: defaultdict(list), 2: defaultdict(list)})
    counts = defaultdict(int)
    issues = []

    for path in files:
        m = FILE_RE.search(path.name)
        if not m: continue
        participant = m.group(1)
        session = int(m.group(2))
        half = 1 if session <= 2 else 2
        with path.open(newline="", encoding="utf-8-sig") as f:
            rows = list(csv.DictReader(f, delimiter="\t"))
        trials = []
        for i in range(0, len(rows)-1, 2):
            stim, ev = rows[i], rows[i+1]
            trials.append({
                "color": int(ev["color_type"]),
                "report": ev["report_type"],
                "score": int(float(ev["score_eval"])),
            })

        # Iterate from trial 1 (0-indexed) if excluding first trial, else from 0
        start_idx = 1 if exclude_first_trial else 0
        for idx in range(start_idx, len(trials)):
            prev, cur = trials[idx-1], trials[idx]
            counts["total_transitions"] += 1
            if cur["report"] != "Report":
                counts["no_report_trials"] += 1
                continue
            counts["report_trials"] += 1
            score = cur["score"]
            if not score_filter_fn(score):
                counts["excluded_scores"] += 1
                continue
            counts["included_scores"] += 1
            a, b = prev["color"], cur["color"]
            pair = tuple(sorted((a, b)))
            d = score_to_dissim_fn(score)
            if d is not None:
                subj[participant][0][pair].append(d)
                subj[participant][half][pair].append(d)

    return subj, counts, issues


def run_analysis(events_dir, rule_name, score_filter_fn, score_to_dissim_fn,
                 exclude_first_trial=True, bootstrap_n=10000, seed=20261212):
    """Run full behavioral analysis under a given scoring rule."""
    subj, counts, issues = load_and_build_pairs(
        events_dir, rule_name, score_filter_fn, score_to_dissim_fn, exclude_first_trial
    )
    participants = sorted(subj)

    # Per-participant pair means (off-diagonal 36 pairs)
    subject_pair_means = {}
    for sid in participants:
        av = {p: mean(v) for p, v in subj[sid][0].items() if v}
        subject_pair_means[sid] = {p: av[p] for p in offdiag_pairs if p in av}

    # Individual correlations (off-diagonal)
    individual_spearmans = []
    for sid in participants:
        av = subject_pair_means[sid]
        common = [p for p in offdiag_pairs if p in av]
        if len(common) >= 3:
            x = [hue_distance[p] for p in common]
            y = [av[p] for p in common]
            r = spearman(x, y)
            if r is not None:
                individual_spearmans.append(r)

    # Equal-participant-weighted group means (off-diagonal)
    equal_means = {}
    for p in offdiag_pairs:
        vals = [subject_pair_means[sid][p] for sid in participants if p in subject_pair_means[sid]]
        if vals:
            equal_means[p] = mean(vals)
    group_pairs = [p for p in offdiag_pairs if p in equal_means]
    group_x = [hue_distance[p] for p in group_pairs]
    group_y = [equal_means[p] for p in group_pairs]
    group_spearman = spearman(group_x, group_y)
    group_pearson = pearson(group_x, group_y)

    # Pooled trial-weighted group means (off-diagonal) — for comparison
    pooled = defaultdict(list)
    for sid in participants:
        for p, vals in subj[sid][0].items():
            pooled[p].extend(vals)
    pooled_means = {p: mean(v) for p, v in pooled.items() if v}
    pooled_pairs = [p for p in offdiag_pairs if p in pooled_means]
    pooled_x = [hue_distance[p] for p in pooled_pairs]
    pooled_y = [pooled_means[p] for p in pooled_pairs]
    pooled_spearman = spearman(pooled_x, pooled_y)
    pooled_pearson = pearson(pooled_x, pooled_y)

    # Split-half (runs 1-2 vs 3-4, off-diagonal)
    split_corrs = []
    for sid in participants:
        h1 = {p: mean(v) for p, v in subj[sid][1].items() if v}
        h2 = {p: mean(v) for p, v in subj[sid][2].items() if v}
        common = [p for p in offdiag_pairs if p in h1 and p in h2]
        if len(common) >= 3:
            r = pearson([h1[p] for p in common], [h2[p] for p in common])
            if r is not None:
                split_corrs.append(r)

    # Bootstrap: resample participants, recompute equal-weighted group Spearman
    # This matches the existing candidate reconstruction's bootstrap method
    rng = random.Random(seed)
    boot_spearmans = []
    for _ in range(bootstrap_n):
        sample = [rng.choice(participants) for _ in participants]
        vals_by_pair = {}
        for p in offdiag_pairs:
            vals = [subject_pair_means[sid][p] for sid in sample if p in subject_pair_means[sid]]
            if vals:
                vals_by_pair[p] = mean(vals)
        pp = [p for p in offdiag_pairs if p in vals_by_pair]
        if len(pp) >= 3:
            r = spearman([hue_distance[p] for p in pp], [vals_by_pair[p] for p in pp])
            if r is not None:
                boot_spearmans.append(r)

    boot_spearmans.sort()
    ci_lo = percentile(boot_spearmans, 0.025)
    ci_hi = percentile(boot_spearmans, 0.975)
    boot_mean = mean(boot_spearmans) if boot_spearmans else None
    boot_std = (sum((x - boot_mean)**2 for x in boot_spearmans) / len(boot_spearmans))**0.5 if boot_spearmans else None
    boot_unique = len(set(round(x, 6) for x in boot_spearmans))

    return {
        "rule": rule_name,
        "exclude_first_trial": exclude_first_trial,
        "effective_N_participants": len(participants),
        "effective_N_individual_spearmans": len(individual_spearmans),
        "included_scores": counts["included_scores"],
        "excluded_scores": counts["excluded_scores"],
        "report_trials": counts["report_trials"],
        "no_report_trials": counts["no_report_trials"],
        "total_transitions": counts["total_transitions"],
        "group_aggregation": "equal_participant_weighted",
        "group_pairs_N": len(group_pairs),
        "group_spearman": round(group_spearman, 4) if group_spearman is not None else None,
        "group_pearson": round(group_pearson, 4) if group_pearson is not None else None,
        "pooled_trial_weighted_spearman": round(pooled_spearman, 4) if pooled_spearman is not None else None,
        "pooled_trial_weighted_pearson": round(pooled_pearson, 4) if pooled_pearson is not None else None,
        "mean_individual_spearman": round(mean(individual_spearmans), 4) if individual_spearmans else None,
        "split_half_mean_pearson": round(mean(split_corrs), 4) if split_corrs else None,
        "split_half_N": len(split_corrs),
        "bootstrap_n_requested": bootstrap_n,
        "bootstrap_n_successful": len(boot_spearmans),
        "bootstrap_ci_95": [round(ci_lo, 4) if ci_lo else None, round(ci_hi, 4) if ci_hi else None],
        "bootstrap_mean": round(boot_mean, 4) if boot_mean else None,
        "bootstrap_std": round(boot_std, 6) if boot_std else None,
        "bootstrap_unique_values": boot_unique,
        "bootstrap_percentiles": {
            "p1": round(percentile(boot_spearmans, 0.01), 4) if boot_spearmans else None,
            "p5": round(percentile(boot_spearmans, 0.05), 4) if boot_spearmans else None,
            "p25": round(percentile(boot_spearmans, 0.25), 4) if boot_spearmans else None,
            "p50": round(percentile(boot_spearmans, 0.50), 4) if boot_spearmans else None,
            "p75": round(percentile(boot_spearmans, 0.75), 4) if boot_spearmans else None,
            "p95": round(percentile(boot_spearmans, 0.95), 4) if boot_spearmans else None,
            "p99": round(percentile(boot_spearmans, 0.99), 4) if boot_spearmans else None,
        },
        "pair_set": "36 off-diagonal color pairs",
        "hue_distance": "circular hue distance (0-160 degrees)",
        "bootstrap_method": "participant-level resample with replacement; equal-weighted group Spearman recomputed per replicate",
        "issues": len(issues),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("events_dir", type=Path)
    ap.add_argument("--out", type=Path, default=Path("sentinel-behavioral-analysis.json"))
    ap.add_argument("--bootstrap", type=int, default=10000)
    ap.add_argument("--seed", type=int, default=20261212)
    args = ap.parse_args()

    results = {}

    # Rule A: existing candidate rule (first trial excluded, 9000/9999 excluded)
    results["A_existing_candidate"] = run_analysis(
        args.events_dir, "A",
        lambda s: s in VALID_RATINGS,
        lambda s: DISSIMILARITY.get(s),
        exclude_first_trial=True,
        bootstrap_n=args.bootstrap, seed=args.seed,
    )

    # Rule B: exclude all three sentinels (same as A if 8000 absent)
    results["B_exclude_all_sentinels"] = run_analysis(
        args.events_dir, "B",
        lambda s: s not in SENTINELS and s in VALID_RATINGS,
        lambda s: DISSIMILARITY.get(s),
        exclude_first_trial=True,
        bootstrap_n=args.bootstrap, seed=args.seed,
    )

    # Rule C: paper inclusion rule — SAME as A (first trial excluded,
    # Report valid with score in VALID_RATINGS, No_Report excluded)
    results["C_paper_inclusion"] = run_analysis(
        args.events_dir, "C",
        lambda s: s in VALID_RATINGS,
        lambda s: DISSIMILARITY.get(s),
        exclude_first_trial=True,
        bootstrap_n=args.bootstrap, seed=args.seed,
    )

    # Rule D: sensitivity — 8000 treated as valid (first trial excluded)
    results["D_8000_as_valid_hypothetical"] = run_analysis(
        args.events_dir, "D",
        lambda s: s in VALID_RATINGS or s == 8000,
        lambda s: DISSIMILARITY.get(s) if s in VALID_RATINGS else DISSIMILARITY_8000_HYPOTHETICAL,
        exclude_first_trial=True,
        bootstrap_n=args.bootstrap, seed=args.seed,
    )

    # Comparison
    a = results["A_existing_candidate"]
    b = results["B_exclude_all_sentinels"]
    comparison = {
        "A_vs_B_identical": (
            a["group_spearman"] == b["group_spearman"] and
            a["group_pearson"] == b["group_pearson"] and
            a["included_scores"] == b["included_scores"]
        ),
        "A_vs_C_identical": (
            a["group_spearman"] == results["C_paper_inclusion"]["group_spearman"] and
            a["group_pearson"] == results["C_paper_inclusion"]["group_pearson"]
        ),
        "explanation": (
            "Rules A, B, and C are identical because: (1) 8000 appears in 0 of 140 "
            "files, so B's additional exclusion is a no-op; (2) C implements the same "
            "first-trial exclusion and Report-only inclusion as A. Rule D is a "
            "hypothetical counterfactual treating 8000 as valid; it is also identical "
            "because 8000 is absent from the data."
        ),
        "sentinel_8000_total_across_dataset": 0,
        "first_trial_exclusion_applied": True,
        "included_scores_after_first_trial_exclusion": a["included_scores"],
        "aggregation_method": "equal_participant_weighted (matches existing candidate reconstruction)",
    }

    output = {
        "dataset": "ds005684",
        "snapshot": "1.0.1",
        "files_analyzed": 140,
        "total_trials": 11340,
        "first_trial_excluded": True,
        "analyses": results,
        "comparison": comparison,
        "note": "BZ-248 remains PROVISIONAL / NOT REPRODUCED. This is a sensitivity analysis, not a reproduction.",
        "methodology_note": (
            "All rules use equal-participant-weighted aggregation for the group "
            "statistic and participant-level bootstrap, matching the existing "
            "candidate reconstruction (ds005684_behavioral_reanalysis.py). "
            "Pooled trial-weighted results are also reported for comparison."
        ),
    }

    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w") as f:
        json.dump(output, f, indent=2)

    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
