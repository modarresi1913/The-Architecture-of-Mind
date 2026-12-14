#!/usr/bin/env python3
"""Full-dataset sentinel audit for OpenNeuro ds005684 v1.0.1 events.tsv files.

This script inspects all 140 events.tsv files and counts every occurrence
of sentinel values (8000, 9000, 9999), ordinary response values, and
unexpected codes. It separates Report and No_Report trials, records
first-trial vs subsequent-trial occurrences, and preserves per-file
hashes and counts.

Outputs:
  - sentinel-audit-by-file.csv: per-file counts
  - sentinel-audit-summary.json: aggregate summary
  - sentinel-audit-unexpected.csv: any unexpected score values

Usage:
  python ds005684_sentinel_audit.py /path/to/events_dir --out /path/to/output

The events_dir should contain files named like:
  sub-XX_ses-YY_func_sub-XX_ses-YY_task-color_run-ZZ_events.tsv
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
from collections import Counter
from pathlib import Path

# Known sentinel values from source code (task_0212_block1_CB1.sce L748-780)
SENTINELS = {8000, 9000, 9999}

# Valid ratings from source code response-area logic (L748-780)
# 0 is NOT producible by the task code
VALID_RATINGS = {-4, -3, -2, -1, 1, 2, 3, 4}

# Expected columns per BIDS events.json
EXPECTED_COLUMNS = {"onset", "duration", "color_type", "report_type", "timing_type", "score_eval"}

FILE_RE = re.compile(r"sub-(\d+)_ses-(\d+)_func_.*_events\.tsv$")


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def classify_score(score_val):
    """Classify a score_eval value into a category."""
    if score_val is None:
        return "missing"
    if score_val == 8000:
        return "sentinel_8000"
    if score_val == 9000:
        return "sentinel_9000"
    if score_val == 9999:
        return "sentinel_9999"
    if score_val in VALID_RATINGS:
        return "valid_rating"
    return f"unexpected_{score_val}"


def audit_file(path: Path) -> dict:
    """Audit a single events.tsv file."""
    name = path.name
    m = FILE_RE.search(name)
    participant = m.group(1) if m else ""
    session = m.group(2) if m else ""

    with path.open(newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f, delimiter="\t")
        columns = set(reader.fieldnames or [])
        rows = list(reader)

    missing_cols = sorted(EXPECTED_COLUMNS - columns)
    extra_cols = sorted(columns - EXPECTED_COLUMNS)

    # Counters
    counts = Counter()
    unexpected_values = []
    file_hash = sha256(path)

    # Initialize all expected keys to 0 so they appear even when count is zero
    for sentinel in [8000, 9000, 9999]:
        for suffix in ["total", "first_trial", "subsequent", "in_report", "in_no_report"]:
            counts[f"sentinel_{sentinel}_{suffix}"] = 0
    for suffix in ["total", "first_trial", "subsequent", "in_report", "in_no_report"]:
        counts[f"valid_rating_{suffix}"] = 0
    for v in VALID_RATINGS:
        counts[f"rating_value_{v}"] = 0
    counts["total_rows"] = 0
    counts["total_trials"] = 0

    counts["total_rows"] = len(rows)

    # Check for missing columns
    if missing_cols:
        counts["error_missing_columns"] = 1

    # Process as Stim/Eval pairs (trials)
    n_pairs = len(rows) // 2
    counts["total_trials"] = n_pairs
    if len(rows) % 2 != 0:
        counts["error_odd_row_count"] = 1

    for trial_idx in range(n_pairs):
        stim_row = rows[trial_idx * 2]
        eval_row = rows[trial_idx * 2 + 1]
        trial_no = trial_idx + 1  # 1-indexed

        # Parse score_eval from Eval row
        raw_score = eval_row.get("score_eval", "")
        try:
            score = int(float(raw_score))
        except (TypeError, ValueError):
            score = None

        report_type = eval_row.get("report_type", "")
        category = classify_score(score)

        # Count by category
        counts[f"cat_{category}"] += 1

        # Count by trial position
        if trial_no == 1:
            counts[f"first_trial_cat_{category}"] += 1
        else:
            counts[f"subsequent_trial_cat_{category}"] += 1

        # Count by report type
        if report_type == "Report":
            counts[f"report_cat_{category}"] += 1
        elif report_type == "No_Report":
            counts[f"no_report_cat_{category}"] += 1
        else:
            counts[f"unknown_report_type_{report_type}"] += 1

        # Track unexpected values
        if category.startswith("unexpected_") or category == "missing":
            unexpected_values.append({
                "trial": trial_no,
                "report_type": report_type,
                "timing_type": eval_row.get("timing_type", ""),
                "score_eval_raw": raw_score,
                "score_parsed": str(score),
                "category": category,
            })

        # Also count specific sentinel values for easy lookup
        if score == 8000:
            counts["sentinel_8000_total"] += 1
            if trial_no == 1:
                counts["sentinel_8000_first_trial"] += 1
            else:
                counts["sentinel_8000_subsequent"] += 1
            if report_type == "Report":
                counts["sentinel_8000_in_report"] += 1
            elif report_type == "No_Report":
                counts["sentinel_8000_in_no_report"] += 1
        elif score == 9000:
            counts["sentinel_9000_total"] += 1
            if trial_no == 1:
                counts["sentinel_9000_first_trial"] += 1
            else:
                counts["sentinel_9000_subsequent"] += 1
            if report_type == "Report":
                counts["sentinel_9000_in_report"] += 1
            elif report_type == "No_Report":
                counts["sentinel_9000_in_no_report"] += 1
        elif score == 9999:
            counts["sentinel_9999_total"] += 1
            if trial_no == 1:
                counts["sentinel_9999_first_trial"] += 1
            else:
                counts["sentinel_9999_subsequent"] += 1
            if report_type == "Report":
                counts["sentinel_9999_in_report"] += 1
            elif report_type == "No_Report":
                counts["sentinel_9999_in_no_report"] += 1
        elif score in VALID_RATINGS:
            counts["valid_rating_total"] += 1
            if trial_no == 1:
                counts["valid_rating_first_trial"] += 1
            else:
                counts["valid_rating_subsequent"] += 1
            if report_type == "Report":
                counts["valid_rating_in_report"] += 1
            elif report_type == "No_Report":
                counts["valid_rating_in_no_report"] += 1
            # Count individual rating values
            counts[f"rating_value_{score}"] += 1

    return {
        "file": name,
        "participant": participant,
        "session": session,
        "sha256": file_hash,
        "row_count": len(rows),
        "trial_count": n_pairs,
        "missing_columns": ",".join(missing_cols) if missing_cols else "",
        "extra_columns": ",".join(extra_cols) if extra_cols else "",
        **dict(counts),
    }, unexpected_values


def main() -> int:
    ap = argparse.ArgumentParser(description="Sentinel audit for ds005684 events.tsv files")
    ap.add_argument("events_dir", type=Path, help="Directory containing events.tsv files")
    ap.add_argument("--out", type=Path, default=Path("sentinel-audit-output"), help="Output directory")
    args = ap.parse_args()

    events_dir = args.events_dir.resolve()
    files = sorted(events_dir.glob("*_events.tsv"))
    if not files:
        raise SystemExit(f"No events.tsv files found in {events_dir}")

    args.out.mkdir(parents=True, exist_ok=True)

    all_summaries = []
    all_unexpected = []

    for path in files:
        summary, unexpected = audit_file(path)
        all_summaries.append(summary)
        for u in unexpected:
            u["file"] = path.name
            all_unexpected.append(u)

    # Collect all column names
    summary_fields = sorted({k for row in all_summaries for k in row})

    # Write per-file CSV
    with (args.out / "sentinel-audit-by-file.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=summary_fields)
        w.writeheader()
        w.writerows(all_summaries)

    # Write unexpected values CSV
    if all_unexpected:
        unexpected_fields = ["file", "trial", "report_type", "timing_type", "score_eval_raw", "score_parsed", "category"]
        with (args.out / "sentinel-audit-unexpected.csv").open("w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=unexpected_fields)
            w.writeheader()
            w.writerows(all_unexpected)
    else:
        (args.out / "sentinel-audit-unexpected.csv").write_text("")

    # Aggregate summary
    total_sentinel_8000 = sum(s.get("sentinel_8000_total", 0) for s in all_summaries)
    total_sentinel_9000 = sum(s.get("sentinel_9000_total", 0) for s in all_summaries)
    total_sentinel_9999 = sum(s.get("sentinel_9999_total", 0) for s in all_summaries)
    total_valid_ratings = sum(s.get("valid_rating_total", 0) for s in all_summaries)
    total_trials = sum(s.get("total_trials", 0) for s in all_summaries)
    total_rows = sum(s.get("row_count", 0) for s in all_summaries)

    # Count individual rating values across all files
    rating_value_totals = {}
    for s in all_summaries:
        for k, v in s.items():
            if k.startswith("rating_value_"):
                rating_value_totals[k] = rating_value_totals.get(k, 0) + v

    summary_json = {
        "dataset": "ds005684",
        "snapshot": "1.0.1",
        "files_audited": len(all_summaries),
        "files_expected": 140,
        "total_rows": total_rows,
        "total_trials": total_trials,
        "sentinel_counts": {
            "8000_total": total_sentinel_8000,
            "8000_in_report": sum(s.get("sentinel_8000_in_report", 0) for s in all_summaries),
            "8000_in_no_report": sum(s.get("sentinel_8000_in_no_report", 0) for s in all_summaries),
            "8000_first_trial": sum(s.get("sentinel_8000_first_trial", 0) for s in all_summaries),
            "8000_subsequent": sum(s.get("sentinel_8000_subsequent", 0) for s in all_summaries),
            "9000_total": total_sentinel_9000,
            "9000_in_report": sum(s.get("sentinel_9000_in_report", 0) for s in all_summaries),
            "9000_in_no_report": sum(s.get("sentinel_9000_in_no_report", 0) for s in all_summaries),
            "9000_first_trial": sum(s.get("sentinel_9000_first_trial", 0) for s in all_summaries),
            "9000_subsequent": sum(s.get("sentinel_9000_subsequent", 0) for s in all_summaries),
            "9999_total": total_sentinel_9999,
            "9999_in_report": sum(s.get("sentinel_9999_in_report", 0) for s in all_summaries),
            "9999_in_no_report": sum(s.get("sentinel_9999_in_no_report", 0) for s in all_summaries),
            "9999_first_trial": sum(s.get("sentinel_9999_first_trial", 0) for s in all_summaries),
            "9999_subsequent": sum(s.get("sentinel_9999_subsequent", 0) for s in all_summaries),
        },
        "valid_rating_counts": {
            "total": total_valid_ratings,
            "in_report": sum(s.get("valid_rating_in_report", 0) for s in all_summaries),
            "in_no_report": sum(s.get("valid_rating_in_no_report", 0) for s in all_summaries),
            "first_trial": sum(s.get("valid_rating_first_trial", 0) for s in all_summaries),
            "subsequent": sum(s.get("valid_rating_subsequent", 0) for s in all_summaries),
            "by_value": {k: v for k, v in sorted(rating_value_totals.items())},
        },
        "unexpected_values_count": len(all_unexpected),
        "unexpected_values": all_unexpected,
        "interpretation": {
            "8000_source": "task_0212_block1_CB1.sce L753, L770: 'clicked at the out of range' / center response",
            "8000_in_events_json": False,
            "9000_source": "task_0212_block1_CB1.sce L774: 'moved cursor, but did not click'",
            "9000_in_events_json": True,
            "9999_source": "task_0212_block1_CB1.sce L777: 'did not move and click'; also L488 for first trial",
            "9999_in_events_json": True,
            "valid_ratings_from_source": "task_0212_block1_CB1.sce L748-780: response-area quadrants produce {-4,-3,-2,-1,1,2,3,4}",
            "zero_producible": False,
        },
    }

    with (args.out / "sentinel-audit-summary.json").open("w", encoding="utf-8") as f:
        json.dump(summary_json, f, indent=2)

    print(json.dumps(summary_json, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
