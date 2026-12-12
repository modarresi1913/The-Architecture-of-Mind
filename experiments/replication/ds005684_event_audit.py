#!/usr/bin/env python3
"""Auditable event-file QA for OpenNeuro ds005684 v1.0.1.

CI note: this script is run by .github/workflows/ds005684-event-audit.yml.

This script does NOT reproduce the project's BZ-248 correlations. It performs
schema, pairing, sentinel-code, first-trial, and per-file SHA-256 checks.
It uses only the Python standard library.

Usage:
  python ds005684_event_audit.py /path/to/ds005684 --out /path/to/audit-output

The dataset must already be materialized (DataLad/git-annex payloads present).
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
from collections import Counter
from pathlib import Path

VALID_RATINGS = {-4, -3, -2, -1, 1, 2, 3, 4}
EXPECTED_COLUMNS = {"onset", "duration", "color_type", "report_type", "timing_type", "score_eval"}
RUN_RE = re.compile(r"sub-(\d+)/ses-(\d+)/func/.*_events\.tsv$")


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def read_sidecar(path: Path) -> dict:
    sidecar = path.with_suffix(".json")
    if not sidecar.exists():
        return {}
    return json.loads(sidecar.read_text(encoding="utf-8"))


def audit_file(path: Path, root: Path) -> tuple[dict, list[dict]]:
    rel = path.relative_to(root).as_posix()
    match = RUN_RE.search(rel)
    issues: list[dict] = []
    counts = Counter()
    with path.open(newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f, delimiter="\t")
        columns = set(reader.fieldnames or [])
        missing = sorted(EXPECTED_COLUMNS - columns)
        if missing:
            issues.append({"file": rel, "trial": "", "severity": "ERROR",
                           "code": "MISSING_COLUMNS", "detail": ",".join(missing)})
        rows = list(reader)

    # The published dataset paper defines trials as a Stim/Eval pair and
    # explicitly omits the first trial of each run in its behavioral tables.
    pairs = []
    if len(rows) % 2:
        issues.append({"file": rel, "trial": "", "severity": "ERROR",
                       "code": "ODD_EVENT_ROW_COUNT", "detail": str(len(rows))})
    for i in range(0, len(rows) - 1, 2):
        a, b = rows[i], rows[i + 1]
        trial_no = i // 2 + 1
        if a.get("timing_type") != "Stim" or b.get("timing_type") != "Eval":
            issues.append({"file": rel, "trial": trial_no, "severity": "ERROR",
                           "code": "PAIR_ORDER", "detail": f"{a.get('timing_type')} -> {b.get('timing_type')}"})
        for field in ("color_type", "report_type", "score_eval"):
            if a.get(field) != b.get(field):
                issues.append({"file": rel, "trial": trial_no, "severity": "ERROR",
                               "code": "PAIR_MISMATCH", "detail": f"{field}: {a.get(field)} != {b.get(field)}"})
        try:
            score = int(float(b.get("score_eval", "")))
        except (TypeError, ValueError):
            score = None
        report = b.get("report_type")
        if report not in {"Report", "No_Report"}:
            issues.append({"file": rel, "trial": trial_no, "severity": "ERROR",
                           "code": "UNKNOWN_REPORT_TYPE", "detail": str(report)})
        if score == 9000:
            counts["score_9000"] += 1
        elif score == 9999:
            counts["score_9999"] += 1
        elif score in VALID_RATINGS:
            counts["rating_code"] += 1
        else:
            counts["other_score_code"] += 1

        # Preserve the first trial in QA but exclude it from the behavioral
        # validity denominators, matching the paper's stated table procedure.
        if trial_no == 1:
            counts["first_trial_omitted"] += 1
            continue

        counts["behavior_trials_after_first"] += 1
        if report == "Report":
            counts["report_trials"] += 1
            if score in VALID_RATINGS:
                counts["valid_report_trials"] += 1
            else:
                counts["invalid_report_trials"] += 1
                issues.append({"file": rel, "trial": trial_no, "severity": "REVIEW",
                               "code": "REPORT_TRIAL_NOT_SUBMITTED",
                               "detail": f"score_eval={score}; paper requires cursor movement and button click within 4000 ms"})
        elif report == "No_Report":
            counts["no_report_trials"] += 1
            # 9999 is the explicit No_Report sentinel. 9000 means the cursor
            # moved but no response was submitted; under the paper's criterion
            # (no decision-button click within 4000 ms), this is also a valid
            # no-report trial. Do not treat cursor movement as a button click.
            if score in {9000, 9999}:
                counts["valid_no_report_trials"] += 1
            else:
                counts["invalid_no_report_trials"] += 1
                issues.append({"file": rel, "trial": trial_no, "severity": "REVIEW",
                               "code": "NO_REPORT_BUTTON_RESPONSE",
                               "detail": f"score_eval={score}; no-report trial has a submitted rating code"})

        try:
            onset = float(a["onset"])
            if not (onset >= 0):
                raise ValueError
        except (KeyError, TypeError, ValueError):
            issues.append({"file": rel, "trial": trial_no, "severity": "ERROR",
                           "code": "INVALID_STIM_ONSET", "detail": str(a.get("onset"))})

    sidecar = read_sidecar(path)
    return ({
        "file": rel,
        "participant": match.group(1) if match else "",
        "session": match.group(2) if match else "",
        "rows": len(rows),
        "trials": len(pairs) if pairs else len(rows) // 2,
        "sha256": sha256(path),
        **dict(counts),
    }, issues)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("dataset_root", type=Path)
    ap.add_argument("--out", type=Path, default=Path("ds005684-event-audit"))
    args = ap.parse_args()
    root = args.dataset_root.resolve()
    files = sorted(root.glob("sub-*/ses-*/func/*_events.tsv"))
    if not files:
        raise SystemExit(f"No events TSV files found under {root}")

    summaries, issues = [], []
    for path in files:
        summary, file_issues = audit_file(path, root)
        summaries.append(summary)
        issues.extend(file_issues)

    args.out.mkdir(parents=True, exist_ok=True)
    summary_fields = sorted({k for row in summaries for k in row})
    with (args.out / "event-file-summary.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=summary_fields)
        w.writeheader()
        w.writerows(summaries)
    issue_fields = ["file", "trial", "severity", "code", "detail"]
    with (args.out / "event-file-issues.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=issue_fields)
        w.writeheader()
        w.writerows(issues)

    manifest = {
        "dataset_expected_doi": "10.18112/openneuro.ds005684.v1.0.1",
        "dataset_root": str(root),
        "event_files_found": len(files),
        "event_files_expected": 140,
        "all_expected_files_present": len(files) == 140,
        "total_rows": sum(x["rows"] for x in summaries),
        "total_trials": sum(x["trials"] for x in summaries),
        "issue_count": len(issues),
        "sha256_scope": "Each materialized events TSV only; not imaging payloads or entire dataset.",
        "first_trial_rule": "First Stim/Eval pair retained in QA but excluded from behavioral validity denominators, per Hirao et al. (2025), Table 3.",
        "valid_report_rule": "score_eval in {-4,-3,-2,-1,1,2,3,4}; paper requires cursor movement and button click within 4000 ms.",
        "valid_no_report_rule": "score_eval in {9000,9999}; 9000 means cursor moved without submission, consistent with no button click; 9999 is the explicit No_Report sentinel.",
        "sentinel_semantics": {"9000": "cursor moved but no response submitted; valid in No_Report when no button click occurred", "9999": "No_Report; no rating required"},
        "limitations": [
            "This is event-file QA, not the BZ-248 correlation reproduction.",
            "The exact BZ-248 estimand, split-half construction, aggregation unit, and per-statistic N must be specified separately.",
            "The event file does not independently prove button-click timing; score codes are used as response indicators. In No_Report, 9000 (cursor moved, no submission) and 9999 (no rating required) are both consistent with no button click.",
            "No NIfTI payload is read or analyzed by this script."
        ],
    }
    (args.out / "audit-manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(manifest, indent=2))
    return 0 if len(files) == 140 and not any(x["severity"] == "ERROR" for x in issues) else 2


if __name__ == "__main__":
    raise SystemExit(main())
