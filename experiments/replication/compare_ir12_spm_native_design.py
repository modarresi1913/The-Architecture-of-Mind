#!/usr/bin/env python3
"""Compare SPM12-native first-level designs with the independent Python event model.

This is an outcome-blind comparison utility. It does not fit voxelwise GLMs,
inspect BOLD values, choose a microtime setting, or declare scientific validity.
"""
from __future__ import annotations

import argparse
import csv
import json
import re
from pathlib import Path

import numpy as np

from ds005684_ir1_2_corrected_design_audit import (
    MICROTIME_BINS,
    build_design,
    pair_events,
    dct_drift_basis,
)


def read_names(path: Path) -> list[str]:
    names: list[str] = []
    with path.open(encoding="utf-8") as f:
        for row in csv.reader(f, delimiter="\t"):
            if len(row) >= 2:
                names.append(row[1])
    return names


def orthonormal_basis(matrix: np.ndarray) -> tuple[np.ndarray, int]:
    u, singular, _ = np.linalg.svd(matrix, full_matrices=False)
    if singular.size == 0:
        return np.empty((matrix.shape[0], 0)), 0
    tol = max(matrix.shape) * np.finfo(float).eps * singular[0]
    rank = int(np.sum(singular > tol))
    return u[:, :rank], rank


def subspace_comparison(a: np.ndarray, b: np.ndarray) -> dict:
    qa, rank_a = orthonormal_basis(a)
    qb, rank_b = orthonormal_basis(b)
    if rank_a == 0 or rank_b == 0:
        return {
            "rank_python": rank_a,
            "rank_spm": rank_b,
            "principal_angles_degrees": [],
            "max_principal_angle_degrees": None,
            "status": "BLOCKED_ZERO_RANK",
        }
    cosines = np.linalg.svd(qa.T @ qb, compute_uv=False)
    cosines = np.clip(cosines, 0.0, 1.0)
    angles = np.degrees(np.arccos(cosines))
    # Different ranks are themselves a mismatch; retain all available angles.
    return {
        "rank_python": rank_a,
        "rank_spm": rank_b,
        "principal_angles_degrees": [float(x) for x in angles],
        "max_principal_angle_degrees": float(np.max(angles)),
        "status": "RANK_MISMATCH" if rank_a != rank_b else "REVIEW_REQUIRED",
    }


def match_task_columns(names: list[str], expected: list[str]) -> tuple[list[int], list[str]]:
    indexes: list[int] = []
    errors: list[str] = []
    for label in expected:
        hits = [i for i, name in enumerate(names) if label in name]
        if len(hits) != 1:
            errors.append(f"{label}: expected exactly one SPM column, found {len(hits)}")
        else:
            indexes.append(hits[0])
    return indexes, errors


def match_motion_columns(names: list[str]) -> tuple[list[int], list[str]]:
    indexes: list[int] = []
    errors: list[str] = []
    for motion_id in range(1, 7):
        hits = [
            i for i, name in enumerate(names)
            if re.search(rf"(?<![A-Za-z0-9])R{motion_id}(?![0-9])", name)
        ]
        if len(hits) != 1:
            errors.append(f"R{motion_id}: expected exactly one SPM motion column, found {len(hits)}")
        else:
            indexes.append(hits[0])
    return indexes, errors


def compare_motion_columns(spm_motion: np.ndarray, source_motion: np.ndarray) -> tuple[bool, float]:
    if spm_motion.shape != source_motion.shape or source_motion.ndim != 2 or source_motion.shape[1] != 6:
        return False, float('inf')
    # SPM12 spm_fMRI_design applies spm_detrend(C) with default p=0.
    expected = source_motion - np.mean(source_motion, axis=0, keepdims=True)
    error = float(np.max(np.abs(spm_motion - expected)))
    return bool(np.allclose(spm_motion, expected, rtol=1e-7, atol=1e-8)), error


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dataset-root", required=True, type=Path)
    ap.add_argument("--motion-root", required=True, type=Path)
    ap.add_argument("--spm-design-root", required=True, type=Path)
    ap.add_argument("--output", required=True, type=Path)
    args = ap.parse_args()

    all_rows: list[dict] = []
    errors: list[str] = []
    for run in range(1, 5):
        sub = "sub-01"
        ses = f"ses-{run:02d}"
        event_path = args.dataset_root / sub / ses / "func" / f"{sub}_{ses}_task-color_run-{run:02d}_events.tsv"
        if not event_path.is_file():
            errors.append(f"run-{run:02d}: missing event file {event_path}")
            continue
        with event_path.open(encoding="utf-8") as f:
            event_rows = list(csv.DictReader(f, delimiter="\t"))
        try:
            stim, reminder = pair_events(event_rows, event_path.as_posix())
        except Exception as exc:
            errors.append(f"run-{run:02d}: event pairing failed: {exc}")
            continue

        motion_candidates = sorted((args.motion_root / "EPIs" / str(run)).glob("rp_*.txt"))
        if len(motion_candidates) != 1:
            errors.append(f"run-{run:02d}: expected one motion file, found {len(motion_candidates)}")
            continue
        motion = np.loadtxt(motion_candidates[0])
        if motion.shape != (832, 6) or not np.isfinite(motion).all():
            errors.append(f"run-{run:02d}: invalid motion matrix shape/content {motion.shape}")
            continue

        for mt in MICROTIME_BINS:
            folder = args.spm_design_root / f"run-{run:02d}-T0-{mt:02d}"
            matrix_path = folder / "SPM-xX-X.csv"
            names_path = folder / "SPM-column-names.tsv"
            highpass_path = folder / "SPM-highpass-X0.csv"
            filtered_path = folder / "SPM-xX-X-highpass-filtered.csv"
            if not all(p.is_file() for p in (matrix_path, names_path, highpass_path, filtered_path)):
                errors.append(f"run-{run:02d} T0={mt}: incomplete SPM export in {folder}")
                continue
            Xspm = np.loadtxt(matrix_path, delimiter=",", ndmin=2)
            X0 = np.loadtxt(highpass_path, delimiter=",", ndmin=2)
            Xhp = np.loadtxt(filtered_path, delimiter=",", ndmin=2)
            spm_names = read_names(names_path)
            if Xspm.shape[0] != 832 or Xspm.shape[1] != len(spm_names):
                errors.append(f"run-{run:02d} T0={mt}: SPM matrix/name dimensions disagree: {Xspm.shape}, {len(spm_names)}")
                continue
            if X0.shape[0] != 832 or Xhp.shape[0] != 832:
                errors.append(f"run-{run:02d} T0={mt}: high-pass/filtered matrix row mismatch: X0={X0.shape}, Xhp={Xhp.shape}")
                continue

            Xpy, py_names, py_metrics = build_design(stim, reminder, mt)
            n_task = py_names.index("intercept")
            py_task = Xpy[:, :n_task]
            task_indexes, task_errors = match_task_columns(spm_names, py_names[:n_task])
            motion_indexes, motion_errors = match_motion_columns(spm_names)
            local_errors = task_errors + motion_errors
            row: dict = {
                "run": run,
                "microtime_bin": mt,
                "python_task_columns": int(n_task),
                "spm_columns": int(Xspm.shape[1]),
                "spm_highpass_columns": int(X0.shape[1]),
                "python_highpass_columns": int(dct_drift_basis().shape[1]),
                "highpass_subspace": subspace_comparison(dct_drift_basis(), X0),
                "python_event_rank": int(np.linalg.matrix_rank(py_task)),
                "spm_full_raw_rank": int(np.linalg.matrix_rank(Xspm)),
                "spm_full_highpass_filtered_rank": int(np.linalg.matrix_rank(Xhp)),
                "task_column_mapping_errors": task_errors,
                "motion_column_mapping_errors": motion_errors,
                "motion_mean_centered_match": False,
                "motion_max_abs_error_after_spm_detrend": None,
                "task_subspace": None,
                "status": "BLOCKED" if local_errors else "REVIEW_REQUIRED",
            }
            if task_indexes:
                spm_task = Xspm[:, task_indexes]
                row["task_subspace"] = subspace_comparison(py_task, spm_task)
            if len(motion_indexes) == 6:
                spm_motion = Xspm[:, motion_indexes]
                matched, max_error = compare_motion_columns(spm_motion, motion)
                row["motion_max_abs_error_after_spm_detrend"] = max_error
                row["motion_mean_centered_match"] = matched
                if not row["motion_mean_centered_match"]:
                    local_errors.append(f"SPM motion columns differ from mean-centred source by max abs {max_error:.9g}")
            row["errors"] = local_errors
            if local_errors:
                row["status"] = "BLOCKED"
            elif (row["task_subspace"] and row["task_subspace"]["status"] == "RANK_MISMATCH") or row["highpass_subspace"]["status"] == "RANK_MISMATCH":
                row["status"] = "BLOCKED"
            all_rows.append(row)

    args.output.parent.mkdir(parents=True, exist_ok=True)
    blocked = [r for r in all_rows if r["status"] == "BLOCKED"]
    summary = {
        "audit_id": "IR12-SPM-NATIVE-DESIGN-COMPARATOR-001",
        "scope": "sub-01; four runs; T0=1 and T0=8; outcome-blind",
        "designs_expected": 8,
        "designs_compared": len(all_rows),
        "status": "BLOCKED" if errors or blocked or len(all_rows) != 8 else "REVIEW_REQUIRED",
        "blocked_designs": len(blocked),
        "global_errors": errors,
        "design_results": all_rows,
        "interpretation": (
            "REVIEW_REQUIRED means exports and structural checks completed; it is not an automatic "
            "scientific pass. Review principal angles, regressor scaling, high-pass basis, serial "
            "correlation, scan indexing, and the declared event assumptions before releasing the gate."
        ),
        "limits": [
            "No BOLD voxel values or neural outcomes are read.",
            "The Python event model is a comparator, not ground truth.",
            "The SPM high-pass-filtered matrix is exported; AR(1) whitening is not claimed because no GLM estimation is run.",
            "No cohort-wide claim follows from this single-subject comparison.",
        ],
    }
    args.output.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2))
    return 2 if summary["status"] == "BLOCKED" else 0


if __name__ == "__main__":
    raise SystemExit(main())
