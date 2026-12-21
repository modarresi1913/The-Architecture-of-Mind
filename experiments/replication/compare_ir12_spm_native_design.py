#!/usr/bin/env python3
"""Compare SPM12-native first-level designs with the independent Python event model.

This is an outcome-blind comparison utility. It does not fit voxelwise GLMs,
inspect BOLD values, choose a microtime setting, or declare scientific validity.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
from pathlib import Path

import numpy as np

DISCARDED_INITIAL_SECONDS = 30.0  # 30 volumes x TR=1.0 s; SPM scan 1 is original volume 31.
SUBSPACE_ANGLE_TOLERANCE_DEGREES = 1e-4
TASK_MATRIX_ABS_TOLERANCE = 1e-8  # SPM CSV exports are written to 12 significant digits.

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
    maximum = float(np.max(angles))
    # Equal rank plus a declared numerical tolerance establishes implementation
    # parity only; it does not validate the scientific event assumptions.
    if rank_a != rank_b:
        status = "RANK_MISMATCH"
    elif maximum <= SUBSPACE_ANGLE_TOLERANCE_DEGREES:
        status = "NUMERICALLY_EQUIVALENT"
    else:
        status = "REVIEW_REQUIRED"
    return {
        "rank_python": rank_a,
        "rank_spm": rank_b,
        "principal_angles_degrees": [float(x) for x in angles],
        "max_principal_angle_degrees": maximum,
        "status": status,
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


def verify_motion_source_hash(hash_path: Path, source_path: Path) -> dict:
    """Independently verify the source-file SHA-256 recorded by the SPM exporter."""
    if not hash_path.is_file():
        return {"verified": False, "reason": "missing_hash_manifest", "expected_sha256": None, "actual_sha256": None}
    fields = hash_path.read_text(encoding="utf-8").strip().split()
    if len(fields) < 2 or not re.fullmatch(r"[0-9a-fA-F]{64}", fields[0]):
        return {"verified": False, "reason": "malformed_hash_manifest", "expected_sha256": None, "actual_sha256": None}
    expected = fields[0].lower()
    actual = hashlib.sha256(source_path.read_bytes()).hexdigest()
    return {
        "verified": expected == actual,
        "reason": "match" if expected == actual else "sha256_mismatch",
        "expected_sha256": expected,
        "actual_sha256": actual,
        "manifest_filename": fields[1],
        "source_filename": source_path.name,
        "filename_match": fields[1] == source_path.name,
    }


def compare_motion_columns(spm_motion: np.ndarray, source_motion: np.ndarray) -> tuple[bool, float]:
    if spm_motion.shape != source_motion.shape or source_motion.ndim != 2 or source_motion.shape[1] != 6:
        return False, float('inf')
    # SPM12 spm_fMRI_design applies spm_detrend(C) with default p=0.
    expected = source_motion - np.mean(source_motion, axis=0, keepdims=True)
    error = float(np.max(np.abs(spm_motion - expected)))
    return bool(np.allclose(spm_motion, expected, rtol=1e-7, atol=1e-8)), error


def expected_condition_events(stim: list[dict], reminder: list[dict]) -> list[tuple[str, float, float]]:
    rows: list[tuple[str, float, float]] = []
    for prefix, source in (("target", stim), ("reminder", reminder)):
        for report in ("Report", "No_Report"):
            for color in range(1, 10):
                label = f"{prefix}_{report}_color_{color}"
                selected = [x for x in source if x["report_type"] == report and int(float(x["color_type"])) == color]
                rows.extend((label, float(x["onset"]) - DISCARDED_INITIAL_SECONDS, 0.0) for x in selected)
    for report in ("Report", "No_Report"):
        for s, e in zip(stim, reminder):
            if s["report_type"] == report:
                rows.append((f"rating_window_{report}", float(s["onset"]) + 1.3 - DISCARDED_INITIAL_SECONDS,
                             float(e["onset"]) - float(s["onset"]) - 3.3))
    for report in ("Report", "No_Report"):
        for s in stim:
            if s["report_type"] == report:
                rows.append((f"pre_stimulus_cue_{report}", float(s["onset"]) - 1.0 - DISCARDED_INITIAL_SECONDS, 1.0))
    rows.extend(("post_color_fixation", float(s["onset"]) + 0.3 - DISCARDED_INITIAL_SECONDS, 1.0) for s in stim)
    rows.append(("initial_reference_color_9", float(stim[0]["onset"]) - 3.0 - DISCARDED_INITIAL_SECONDS, 0.3))
    return rows


def compare_event_manifest(path: Path, expected: list[tuple[str, float, float]]) -> dict:
    with path.open(encoding="utf-8", newline="") as f:
        actual = list(csv.DictReader(f, delimiter="\t"))
    expected_sorted = sorted(expected, key=lambda x: (x[0], x[1], x[2]))
    actual_rows = sorted(
        [(r["condition"], float(r["onset_seconds"]), float(r["duration_seconds"])) for r in actual],
        key=lambda x: (x[0], x[1], x[2]),
    )
    if len(actual_rows) != len(expected_sorted):
        return {"match": False, "actual_rows": len(actual_rows), "expected_rows": len(expected_sorted), "max_abs_error": None}
    diffs = []
    for a, e in zip(actual_rows, expected_sorted):
        if a[0] != e[0]:
            return {"match": False, "actual_rows": len(actual_rows), "expected_rows": len(expected_sorted), "max_abs_error": None}
        diffs.extend((abs(a[1] - e[1]), abs(a[2] - e[2])))
    maximum = max(diffs, default=0.0)
    return {"match": maximum <= 1e-8, "actual_rows": len(actual_rows), "expected_rows": len(expected_sorted), "max_abs_error": float(maximum)}



def matrix_diagnostics(matrix: np.ndarray) -> dict:
    """Report finite-value, zero-column, singular-spectrum and scaled conditioning diagnostics."""
    finite = bool(np.isfinite(matrix).all())
    if not finite:
        return {"finite": False, "shape": list(matrix.shape), "rank": None,
                "singular_values": [], "zero_or_near_zero_columns": [],
                "scaled_condition_number": None}
    norms = np.linalg.norm(matrix, axis=0)
    scale = float(np.max(norms)) if norms.size else 0.0
    threshold = max(scale * 1e-12, np.finfo(float).tiny)
    bad = [int(i) for i, value in enumerate(norms) if value <= threshold]
    keep = [i for i, value in enumerate(norms) if value > threshold]
    if not keep:
        return {"finite": True, "shape": list(matrix.shape), "rank": 0,
                "singular_values": [], "zero_or_near_zero_columns": bad,
                "scaled_condition_number": None, "column_norm_min": float(np.min(norms)) if norms.size else 0.0,
                "column_norm_max": scale}
    scaled = matrix[:, keep] / norms[keep]
    singular = np.linalg.svd(scaled, compute_uv=False)
    tol = max(scaled.shape) * np.finfo(float).eps * singular[0]
    rank = int(np.sum(singular > tol))
    condition = float(singular[0] / singular[-1]) if singular[-1] > 0 else None
    return {"finite": True, "shape": list(matrix.shape), "rank": rank,
            "singular_values": [float(x) for x in singular],
            "zero_or_near_zero_columns": bad,
            "scaled_condition_number": condition,
            "column_norm_min": float(np.min(norms)) if norms.size else 0.0,
            "column_norm_max": scale,
            "column_norm_threshold": threshold}


def read_metadata(path: Path) -> dict:
    metadata = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if chr(9) in line:
            key, value = line.split(chr(9), 1)
            metadata[key] = value
    return metadata


def validate_metadata(metadata: dict, run: int, microtime: int, scan_source: str) -> list[str]:
    errors = []
    expected = {
        "run": str(run), "T0": str(microtime), "fmri_t": "16",
        "TR_seconds": "1.000000000", "scans": "832",
        "high_pass_seconds": "128", "serial_correlation": "AR(1)",
        "motion_columns": "6",
        "motion_transform": "SPM spm_detrend p=0 (column mean-centering)",
        "event_time_origin": "BIDS original run onset; shifted to retained-volume-31 origin",
        "discarded_initial_volumes": "30",
        "discarded_initial_seconds": "30.000000000",
    }
    for key, value in expected.items():
        if metadata.get(key) != value:
            errors.append(f"metadata {key}: expected {value!r}, found {metadata.get(key)!r}")
    if metadata.get("SPM_version") != "SPM12":
        errors.append(f"unexpected SPM version: {metadata.get('SPM_version')!r}")
    if not metadata.get("motion_sha256"):
        errors.append("missing motion_sha256 in design metadata")
    allowed_scan_sources = {
        "actual preprocessed swar volumes",
        "design-only repeated mean-EPI placeholder; no GLM estimation permitted",
    }
    if scan_source not in allowed_scan_sources:
        errors.append(f"unrecognized scan_source metadata: {scan_source!r}")
    if metadata.get("basis") != "canonical HRF; derivatives [0 0]":
        errors.append(f"unexpected basis setting: {metadata.get('basis')!r}")
    return errors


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
            event_manifest_path = folder / "SPM-condition-events.tsv"
            scan_list_path = folder / "SPM-scan-list.txt"
            metadata_path = folder / "SPM-design-metadata.txt"
            motion_hash_path = folder / "motion-source-sha256.txt"
            if not all(p.is_file() for p in (matrix_path, names_path, highpass_path, filtered_path, event_manifest_path, scan_list_path, metadata_path, motion_hash_path)):
                errors.append(f"run-{run:02d} T0={mt}: incomplete SPM export in {folder}")
                continue
            Xspm = np.loadtxt(matrix_path, delimiter=",", ndmin=2)
            X0 = np.loadtxt(highpass_path, delimiter=",", ndmin=2)
            Xhp = np.loadtxt(filtered_path, delimiter=",", ndmin=2)
            spm_names = read_names(names_path)
            metadata = read_metadata(metadata_path)
            if Xspm.shape[0] != 832 or Xspm.shape[1] != len(spm_names):
                errors.append(f"run-{run:02d} T0={mt}: SPM matrix/name dimensions disagree: {Xspm.shape}, {len(spm_names)}")
                continue
            if X0.shape[0] != 832 or Xhp.shape[0] != 832:
                errors.append(f"run-{run:02d} T0={mt}: high-pass/filtered matrix row mismatch: X0={X0.shape}, Xhp={Xhp.shape}")
                continue

            Xpy, py_names, py_metrics = build_design(stim, reminder, mt)
            n_task = py_names.index("intercept")
            py_task = Xpy[:, :n_task]
            event_manifest = compare_event_manifest(event_manifest_path, expected_condition_events(stim, reminder))
            motion_hash = verify_motion_source_hash(motion_hash_path, motion_candidates[0])
            scan_lines = scan_list_path.read_text(encoding="utf-8").splitlines()
            scan_indices = [int(line.split("\t", 1)[0]) for line in scan_lines if "\t" in line]
            scan_list_valid = len(scan_lines) == 832 and scan_indices == list(range(1, 833))
            task_indexes, task_errors = match_task_columns(spm_names, py_names[:n_task])
            motion_indexes, motion_errors = match_motion_columns(spm_names)
            metadata_errors = validate_metadata(metadata, run, mt, metadata.get("scan_source", ""))
            raw_diag = matrix_diagnostics(Xspm)
            hp_diag = matrix_diagnostics(Xhp)
            highpass_diag = matrix_diagnostics(X0)
            local_errors = task_errors + motion_errors + metadata_errors
            if not raw_diag["finite"] or not hp_diag["finite"] or not highpass_diag["finite"]:
                local_errors.append("non-finite values in raw, filtered, or high-pass matrix")
            if raw_diag["zero_or_near_zero_columns"]:
                local_errors.append(f"raw design has zero/near-zero columns: {raw_diag['zero_or_near_zero_columns']}")
            if hp_diag["zero_or_near_zero_columns"]:
                local_errors.append(f"high-pass-filtered design has zero/near-zero columns: {hp_diag['zero_or_near_zero_columns']}")
            if highpass_diag["zero_or_near_zero_columns"]:
                local_errors.append(f"high-pass basis has zero/near-zero columns: {highpass_diag['zero_or_near_zero_columns']}")
            if not event_manifest["match"]:
                local_errors.append("SPM condition onset/duration manifest differs from independent reconstruction")
            if not scan_list_valid:
                local_errors.append("SPM scan list is not exactly 832 sequential entries")
            if not motion_hash["verified"] or not motion_hash.get("filename_match", False):
                local_errors.append(f"motion source SHA-256 provenance failed: {motion_hash['reason']}")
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
                "raw_design_diagnostics": raw_diag,
                "highpass_basis_diagnostics": highpass_diag,
                "highpass_filtered_design_diagnostics": hp_diag,
                "model_metadata": metadata,
                "model_metadata_errors": metadata_errors,
                "task_column_mapping_errors": task_errors,
                "event_manifest": event_manifest,
                "scan_list_valid": scan_list_valid,
                "scan_list_rows": len(scan_lines),
                "motion_column_mapping_errors": motion_errors,
                "motion_source_sha256": motion_hash,
                "motion_mean_centered_match": False,
                "motion_max_abs_error_after_spm_detrend": None,
                "task_subspace": None,
                "task_max_abs_difference": None,
                "task_elementwise_match": False,
                "status": "BLOCKED" if local_errors else "REVIEW_REQUIRED",
            }
            if task_indexes:
                spm_task = Xspm[:, task_indexes]
                row["task_subspace"] = subspace_comparison(py_task, spm_task)
                task_error = float(np.max(np.abs(py_task - spm_task)))
                row["task_max_abs_difference"] = task_error
                row["task_elementwise_match"] = task_error <= TASK_MATRIX_ABS_TOLERANCE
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
            elif (
                row["task_subspace"]
                and row["task_subspace"]["status"] == "NUMERICALLY_EQUIVALENT"
                and row["highpass_subspace"]["status"] == "NUMERICALLY_EQUIVALENT"
                and row["task_elementwise_match"]
                and row["motion_mean_centered_match"]
            ):
                row["status"] = "PASS_NUMERICAL_EQUIVALENCE"
            all_rows.append(row)

    args.output.parent.mkdir(parents=True, exist_ok=True)
    blocked = [r for r in all_rows if r["status"] == "BLOCKED"]
    numerical_passes = [r for r in all_rows if r["status"] == "PASS_NUMERICAL_EQUIVALENCE"]
    if errors or blocked or len(all_rows) != 8:
        overall_status = "BLOCKED"
    elif len(numerical_passes) == 8:
        overall_status = "PASS_NUMERICAL_EQUIVALENCE"
    else:
        overall_status = "REVIEW_REQUIRED"
    summary = {
        "audit_id": "IR12-SPM-NATIVE-DESIGN-COMPARATOR-001",
        "scope": "sub-01; four runs; T0=1 and T0=8; outcome-blind",
        "designs_expected": 8,
        "designs_compared": len(all_rows),
        "status": overall_status,
        "blocked_designs": len(blocked),
        "numerically_equivalent_designs": len(numerical_passes),
        "numerical_equivalence_criteria": {
            "maximum_task_subspace_angle_degrees": SUBSPACE_ANGLE_TOLERANCE_DEGREES,
            "maximum_task_matrix_absolute_difference": TASK_MATRIX_ABS_TOLERANCE,
            "highpass_subspace_angle_degrees": SUBSPACE_ANGLE_TOLERANCE_DEGREES,
            "motion_source_absolute_difference": 1e-8,
            "event_manifest_absolute_difference_seconds": 1e-8,
        },
        "global_errors": errors,
        "design_results": all_rows,
        "interpretation": (
            "PASS_NUMERICAL_EQUIVALENCE establishes that the exported SPM task regressors and the "
            "independent Python translation agree within declared numerical tolerances for this "
            "sub-01 design-only comparison. It is an implementation-parity result, not a scientific "
            "pass for the event assumptions, preprocessing choices, consciousness hypothesis, or "
            "cohort-wide analysis. No BOLD outcomes or GLM estimates were used."
        ),
        "limits": [
            "No BOLD voxel values or neural outcomes are read.",
            "The Python event model is an independently coded translation of pinned SPM12 timing/convolution semantics, not ground truth for the scientific event assumptions.",
            "The SPM high-pass-filtered matrix is exported; AR(1) whitening is not claimed because no GLM estimation is run.",
            "No cohort-wide claim follows from this single-subject comparison.",
        ],
    }
    args.output.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2))
    return 2 if summary["status"] == "BLOCKED" else 0


if __name__ == "__main__":
    raise SystemExit(main())
