#!/usr/bin/env python3
"""Outcome-blind reconciliation of ds005684 BIDS event labels to task timing.

Reads only the pinned BIDS events.tsv files. No NIfTI payloads or neural outcomes
are loaded. The key check is whether BIDS timing_type=Eval aligns with the
post-evaluation reminder event rather than the rating-screen onset.
"""
from __future__ import annotations

import argparse
import csv
import json
import statistics
from datetime import datetime, timezone
from pathlib import Path

EXPECTED_COMMIT = "87ac231ed1d282d5e1e5d1bd7d210e65ae1152a0"
EXPECTED_DOI = "doi:10.18112/openneuro.ds005684.v1.0.1"
EXPECTED_SUBJECTS = 35
EXPECTED_RUNS_PER_SUBJECT = 4
EXPECTED_EVENTS_PER_TYPE = 81

# Reconstructed from the pinned Presentation task script:
# target color 300 ms + post-color fixation 1,000 ms +
# rating window 4,000 ms + ISI 2,000 ms = reminder onset at +7.300 s.
EXPECTED_REMINDER_OFFSET = 7.3
REMINDER_OFFSET_TOLERANCE = 0.25
REMINDER_OFFSET_BROAD_MIN = 7.0
REMINDER_OFFSET_BROAD_MAX = 8.5


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def summarize(values: list[float]) -> dict:
    ordered = sorted(values)
    return {
        "n": len(values),
        "min_seconds": min(values),
        "p05_seconds": ordered[int(0.05 * (len(ordered) - 1))],
        "median_seconds": statistics.median(values),
        "mean_seconds": statistics.fmean(values),
        "p95_seconds": ordered[int(0.95 * (len(ordered) - 1))],
        "max_seconds": max(values),
    }


def audit_run(path: Path, subject: str, run: str) -> dict:
    rows = read_tsv(path)
    stim = [r for r in rows if r.get("timing_type") == "Stim"]
    eval_rows = [r for r in rows if r.get("timing_type") == "Eval"]
    errors: list[str] = []
    if len(stim) != EXPECTED_EVENTS_PER_TYPE:
        errors.append(f"expected_{EXPECTED_EVENTS_PER_TYPE}_Stim_found_{len(stim)}")
    if len(eval_rows) != EXPECTED_EVENTS_PER_TYPE:
        errors.append(f"expected_{EXPECTED_EVENTS_PER_TYPE}_Eval_found_{len(eval_rows)}")
    if len(stim) != len(eval_rows):
        errors.append("Stim_Eval_pair_count_mismatch")

    offsets: list[float] = []
    delayed_reminders: list[dict] = []
    pair_metadata_mismatches = 0
    nonzero_durations = 0
    for i, (s, e) in enumerate(zip(stim, eval_rows)):
        try:
            stim_onset = float(s["onset"])
            eval_onset = float(e["onset"])
            offset = eval_onset - stim_onset
            offsets.append(offset)
            if abs(offset - EXPECTED_REMINDER_OFFSET) > REMINDER_OFFSET_TOLERANCE:
                if REMINDER_OFFSET_BROAD_MIN <= offset <= REMINDER_OFFSET_BROAD_MAX:
                    delayed_reminders.append({
                        "pair_index": i + 1,
                        "stim_onset": stim_onset,
                        "eval_onset": eval_onset,
                        "offset_seconds": offset,
                        "color_type": s.get("color_type"),
                        "report_type": s.get("report_type"),
                        "score_eval": s.get("score_eval"),
                    })
                else:
                    errors.append(f"reminder_offset_outside_broad_window_pair_{i+1}")
        except (KeyError, ValueError):
            errors.append(f"invalid_onset_pair_{i+1}")
            continue
        for field in ("color_type", "report_type", "score_eval"):
            if s.get(field) != e.get(field):
                pair_metadata_mismatches += 1
                errors.append(f"pair_{i+1}_{field}_mismatch")
        if s.get("duration") != "0":
            nonzero_durations += 1
        if e.get("duration") != "0":
            nonzero_durations += 1

    if pair_metadata_mismatches:
        errors.append(f"pair_metadata_mismatches_{pair_metadata_mismatches}")
    if nonzero_durations:
        errors.append(f"nonzero_event_durations_{nonzero_durations}")

    return {
        "subject": subject,
        "run": run,
        "events_file": str(path),
        "rows_total": len(rows),
        "stim_events": len(stim),
        "eval_events": len(eval_rows),
        "paired_trials": min(len(stim), len(eval_rows)),
        "pair_metadata_mismatches": pair_metadata_mismatches,
        "nonzero_event_durations": nonzero_durations,
        "stim_to_eval_offsets": summarize(offsets) if offsets else None,
        "nominal_reminder_events": len(offsets) - len(delayed_reminders),
        "delayed_reminder_events": len(delayed_reminders),
        "delayed_reminder_examples": delayed_reminders,
        "status": "PASS" if not errors else "BLOCKED",
        "errors": errors,
    }


def audit(root: Path, expected_subjects: int = EXPECTED_SUBJECTS) -> dict:
    root = root.resolve()
    metadata_path = root / "dataset_description.json"
    metadata = json.loads(metadata_path.read_text(encoding="utf-8"))
    doi = metadata.get("DatasetDOI")
    bids_version = metadata.get("BIDSVersion")
    identity_ok = doi == EXPECTED_DOI and bids_version == "1.9.0"

    runs = []
    for s in range(1, expected_subjects + 1):
        subject = f"{s:02d}"
        for r in range(1, EXPECTED_RUNS_PER_SUBJECT + 1):
            run = f"{r:02d}"
            path = root / f"sub-{subject}" / f"ses-{run}" / "func" / (
                f"sub-{subject}_ses-{run}_task-color_run-{run}_events.tsv"
            )
            if not path.is_file():
                runs.append({
                    "subject": f"sub-{subject}", "run": run,
                    "events_file": str(path), "status": "BLOCKED",
                    "errors": ["events_file_missing"],
                })
                continue
            runs.append(audit_run(path, f"sub-{subject}", run))

    total_pairs = sum(x.get("paired_trials", 0) for x in runs)
    passed = sum(x.get("status") == "PASS" for x in runs)
    blocked = len(runs) - passed
    all_individual_offsets = []
    for x in runs:
        if x.get("stim_to_eval_offsets"):
            rows = read_tsv(Path(x["events_file"]))
            stim = [z for z in rows if z.get("timing_type") == "Stim"]
            eval_rows = [z for z in rows if z.get("timing_type") == "Eval"]
            all_individual_offsets.extend(
                float(e["onset"]) - float(s["onset"])
                for s, e in zip(stim, eval_rows)
            )

    overall = summarize(all_individual_offsets) if all_individual_offsets else None
    status = "PASS" if identity_ok and len(runs) == expected_subjects * EXPECTED_RUNS_PER_SUBJECT and blocked == 0 else "BLOCKED"
    return {
        "audit_id": "IR12-TASK-TIMING-RECONCILIATION-001",
        "dataset": "OpenNeuro ds005684 v1.0.1",
        "dataset_commit": EXPECTED_COMMIT,
        "dataset_identity": {"DatasetDOI": doi, "BIDSVersion": bids_version, "pass": identity_ok},
        "status": status,
        "subjects_expected": expected_subjects,
        "runs_expected": expected_subjects * EXPECTED_RUNS_PER_SUBJECT,
        "runs_audited": len(runs),
        "runs_passed": passed,
        "runs_blocked": blocked,
        "paired_trials_total": total_pairs,
        "expected_stim_to_reminder_offset_seconds": EXPECTED_REMINDER_OFFSET,
        "reminder_offset_tolerance_seconds": REMINDER_OFFSET_TOLERANCE,
        "broad_reminder_offset_window_seconds": [REMINDER_OFFSET_BROAD_MIN, REMINDER_OFFSET_BROAD_MAX],
        "nominal_reminder_event_count": sum(x.get("nominal_reminder_events", 0) for x in runs),
        "delayed_reminder_event_count": sum(x.get("delayed_reminder_events", 0) for x in runs),
        "delayed_reminder_examples": [
            {"subject": x["subject"], "run": x["run"], **e}
            for x in runs for e in x.get("delayed_reminder_examples", [])
        ],
        "all_pair_offsets": overall,
        "interpretation": {
            "BIDS_Stim": "Target color presentation; task source specifies 300 ms physical display.",
            "BIDS_Eval": (
                "Timing is consistent with the post-evaluation reminder (PicAfEval), "
                "not the onset of the rating screen. The task source timing decomposition "
                "is 0.3 s target + 1.0 s post-color fixation + 4.0 s rating window + "
                "2.0 s ISI = 7.3 s to reminder."
            ),
            "rating_screen_onset": (
                "Inferred at Stim onset + 1.3 s from the task sequence; not directly "
                "represented as an event row in the BIDS TSV."
            ),
            "button_selection_onset": (
                "Not present in the BIDS events.tsv; exact response-selection timing "
                "cannot be reconstructed from these files."
            ),
            "timing_deviation": (
                "Offsets outside the nominal 7.3 +/- 0.25 s window but within 7.0-8.5 s "
                "are retained as delayed reminders. Their cause cannot be resolved from "
                "BIDS events.tsv alone. Use the observed per-trial Eval timestamp, not "
                "a fixed 7.3-s generated onset."
            ),
            "consequence": (
                "Do not model BIDS timing_type=Eval as the Judge/rating-screen onset. "
                "It is a reminder event. The prior five-column Stim-only LSS screen is "
                "a numerical feasibility screen, not a sufficient final nuisance model."
            ),
        },
        "runs": runs,
        "created_at_utc": datetime.now(timezone.utc).isoformat(),
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--bids-root", required=True, type=Path)
    ap.add_argument("--out-dir", required=True, type=Path)
    ap.add_argument("--expected-subjects", type=int, default=EXPECTED_SUBJECTS)
    args = ap.parse_args()
    result = audit(args.bids_root, args.expected_subjects)
    args.out_dir.mkdir(parents=True, exist_ok=True)
    (args.out_dir / "task-timing-reconciliation.json").write_text(
        json.dumps(result, indent=2) + "\n", encoding="utf-8"
    )
    with (args.out_dir / "task-timing-reconciliation.md").open("w", encoding="utf-8") as f:
        f.write("# IR1.2 Task Timing Reconciliation\n\n")
        f.write(f"**Status:** {result['status']}\n\n")
        f.write(f"- Runs audited: {result['runs_audited']} / {result['runs_expected']}\n")
        f.write(f"- Runs passing: {result['runs_passed']}\n")
        f.write(f"- Paired trials: {result['paired_trials_total']}\n")
        f.write(f"- Expected Stim-to-reminder offset: {result['expected_stim_to_reminder_offset_seconds']} s\n")
        f.write(f"- Nominal reminder events: {result['nominal_reminder_event_count']}\n")
        f.write(f"- Delayed reminder events: {result['delayed_reminder_event_count']}\n")
        f.write(f"- Observed offsets: {json.dumps(result['all_pair_offsets'])}\n\n")
        f.write("## Interpretation\n\n")
        for key, value in result["interpretation"].items():
            f.write(f"- **{key}:** {value}\n")
    print(json.dumps({k: result[k] for k in (
        "status", "runs_audited", "runs_passed", "runs_blocked",
        "paired_trials_total", "nominal_reminder_event_count",
        "delayed_reminder_event_count", "delayed_reminder_examples", "all_pair_offsets"
    )}, indent=2))
    return 0 if result["status"] == "PASS" else 2


if __name__ == "__main__":
    raise SystemExit(main())
