#!/usr/bin/env python3
"""Outcome-blind corrected event-design screen with real SPM motion parameters for one subject."""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
from pathlib import Path

import numpy as np

from ds005684_ir1_2_corrected_design_audit import (
    MICROTIME_BINS,
    N_SCANS,
    build_design,
    pair_events,
)


def normalized_metrics(X: np.ndarray) -> dict:
    norms = np.linalg.norm(X, axis=0)
    zero = np.where(norms <= 1e-12)[0].tolist()
    Xn = X.copy()
    good = norms > 1e-12
    Xn[:, good] /= norms[good]
    singular = np.linalg.svd(Xn, compute_uv=False)
    tol = max(Xn.shape) * np.finfo(float).eps * singular[0]
    rank = int(np.sum(singular > tol))
    cond = float(singular[0] / singular[-1]) if singular[-1] > tol else float("inf")
    return {"rank": rank, "n_columns": int(X.shape[1]), "condition_number": cond, "zero_column_indices": zero}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dataset-root", required=True, type=Path)
    ap.add_argument("--motion-root", required=True, type=Path)
    ap.add_argument("--output-dir", required=True, type=Path)
    ap.add_argument("--subject", default="01", help="two-digit BIDS subject label")
    args = ap.parse_args()
    if len(args.subject) != 2 or not args.subject.isdigit():
        ap.error("--subject must be a two-digit BIDS label, e.g. 01 or 07")

    rows = []
    errors = []
    for run in range(1, 5):
        sub = f"sub-{args.subject}"
        ses = f"ses-{run:02d}"
        event_path = args.dataset_root / sub / ses / "func" / f"{sub}_{ses}_task-color_run-{run:02d}_events.tsv"
        event_rows = list(csv.DictReader(event_path.open(encoding="utf-8"), delimiter="\t"))
        stim, reminder = pair_events(event_rows, event_path.as_posix())

        motion_candidates = sorted((args.motion_root / "EPIs" / str(run)).glob("rp_*.txt"))
        if len(motion_candidates) != 1:
            errors.append(f"run-{run:02d}: expected one rp_*.txt, found {[p.name for p in motion_candidates]}")
            continue
        motion_path = motion_candidates[0]
        motion = np.loadtxt(motion_path)
        if motion.shape != (N_SCANS, 6):
            errors.append(f"run-{run:02d}: motion shape {motion.shape}, expected {(N_SCANS, 6)}")
            continue
        if not np.isfinite(motion).all():
            errors.append(f"run-{run:02d}: motion file contains non-finite values")
            continue

        for microtime_bin in MICROTIME_BINS:
            event_X, event_names, event_metrics = build_design(stim, reminder, microtime_bin)
            X = np.column_stack([event_X, motion])
            names = event_names + [f"motion_{i}" for i in range(1, 7)]
            metrics = normalized_metrics(X)
            rows.append({
                "subject": sub,
                "run": run,
                "microtime_bin": microtime_bin,
                "rank": metrics["rank"],
                "n_columns": metrics["n_columns"],
                "full_rank": metrics["rank"] == metrics["n_columns"],
                "condition_number": metrics["condition_number"],
                "zero_motion_or_design_columns": ";".join(str(i) for i in metrics["zero_column_indices"]),
                "event_only_condition_number": event_metrics["condition_number"],
                "motion_file": str(motion_path),
                "motion_sha256": hashlib.sha256(motion_path.read_bytes()).hexdigest(),
                "max_abs_translation_mm": [float(x) for x in np.max(np.abs(motion[:, :3]), axis=0)],
                "max_abs_rotation_radians": [float(x) for x in np.max(np.abs(motion[:, 3:]), axis=0)],
                "mean_sum_abs_translation_step_mm": float(np.mean(np.sum(np.abs(np.diff(motion[:, :3], axis=0)), axis=1))),
                "design_columns": names,
            })

    args.output_dir.mkdir(parents=True, exist_ok=True)
    csv_path = args.output_dir / f"sub-{args.subject}-design-with-motion.csv"
    if rows:
        with csv_path.open("w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=list(rows[0]))
            writer.writeheader()
            writer.writerows(rows)

    rank_failures = [r for r in rows if not r["full_rank"]]
    finite = [float(r["condition_number"]) for r in rows if np.isfinite(float(r["condition_number"]))]
    summary = {
        "audit_id": f"IR12-DESIGN-WITH-MOTION-SUB-{args.subject}-001",
        "subject": f"sub-{args.subject}",
        "runs_expected": 4,
        "designs_expected": 8,
        "designs_evaluated": len(rows),
        "status": "PASS_SCREEN" if not errors and len(rows) == 8 and not rank_failures else "BLOCKED",
        "columns_per_design": 62,
        "rank_failures": len(rank_failures),
        "condition_number_min": min(finite) if finite else None,
        "condition_number_median": float(np.median(finite)) if finite else None,
        "condition_number_max": max(finite) if finite else None,
        "errors": errors,
        "rank_failure_rows": rank_failures,
        "outcome_blind": True,
        "interpretation": "Event-design plus actual SPM realignment confounds only; no BOLD voxel arrays, GLM betas, decoding scores, or neural outcomes were read.",
        "limitation": "One-subject design-with-motion feasibility only. The full primary cohort still requires motion parameters and the same screen for every included participant.",
    }
    (args.output_dir / f"sub-{args.subject}-design-with-motion-summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))
    return 0 if summary["status"] == "PASS_SCREEN" else 2


if __name__ == "__main__":
    raise SystemExit(main())
