#!/usr/bin/env python3
"""Outcome-blind per-run NIfTI geometry audit for ds005684 IR1.2.

Reads NIfTI headers only. It never loads voxel arrays or neural outcomes.
A PASS requires the complete expected run inventory and all declared checks.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

EXPECTED_RUNS = 140
EXPECTED_DATASET_DOI = "doi:10.18112/openneuro.ds005684.v1.0.1"
EXPECTED_BIDS_VERSION = "1.9.0"
NAME_RE = re.compile(r"^(sub-[^_]+)_ses-([^_]+)_task-([^_]+)_run-([^_]+)_bold\.nii\.gz$")


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def matrix_max_abs_delta(a, b) -> float:
    import numpy as np
    return float(np.max(np.abs(np.asarray(a, dtype=float) - np.asarray(b, dtype=float))))


def inspect_nifti(path: Path) -> dict:
    import nibabel as nib
    import numpy as np

    img = nib.load(str(path), mmap=True)
    hdr = img.header
    qform, qcode = hdr.get_qform(coded=True)
    sform, scode = hdr.get_sform(coded=True)
    qcode, scode = int(qcode), int(scode)
    affine = np.asarray(img.affine, dtype=float)
    zooms = [float(x) for x in hdr.get_zooms()]
    shape = [int(x) for x in img.shape]
    q_delta = matrix_max_abs_delta(qform, sform) if qcode > 0 and scode > 0 else None
    # World-space bounds are computed from the eight voxel-grid corner centres.
    corners = np.array([
        [i, j, k, 1.0]
        for i in (0, max(shape[0] - 1, 0))
        for j in (0, max(shape[1] - 1, 0))
        for k in (0, max(shape[2] - 1, 0))
    ])
    world = (affine @ corners.T).T[:, :3]
    bounds = [[float(world[:, axis].min()), float(world[:, axis].max())] for axis in range(3)]
    return {
        "shape": shape,
        "zooms": zooms,
        "datatype": str(hdr.get_data_dtype()),
        "affine": affine.tolist(),
        "orientation": list(nib.aff2axcodes(affine)),
        "qform_code": qcode,
        "sform_code": scode,
        "qform": np.asarray(qform).tolist() if qform is not None else None,
        "sform": np.asarray(sform).tolist() if sform is not None else None,
        "qform_sform_max_abs_delta": q_delta,
        "spatial_bounds_world": bounds,
        "temporal_unit": hdr.get_xyzt_units()[1],
        "tr_seconds": (float(zooms[3]) if hdr.get_xyzt_units()[1] == "sec" else (float(zooms[3]) / 1000.0 if hdr.get_xyzt_units()[1] == "msec" else (float(zooms[3]) / 1e6 if hdr.get_xyzt_units()[1] == "usec" else None))) if len(zooms) > 3 else None,
        "nifti_sha256": sha256(path),
        "nifti_bytes": path.stat().st_size,
    }


def audit(root: Path, expected_runs: int = EXPECTED_RUNS, affine_tolerance: float = 1e-4, expected_subjects: int = 35, expected_runs_per_subject: int = 4) -> dict:
    root = root.resolve()
    # Include compressed and uncompressed NIfTI candidates so an unexpected
    # extra .nii payload cannot be silently ignored by a .nii.gz-only glob.
    files = sorted(root.glob("sub-*/ses-*/func/*_bold.nii*"))
    metadata_path = root / "dataset_description.json"
    metadata_errors = []
    dataset_doi = None
    bids_version = None
    try:
        dataset_metadata = json.loads(metadata_path.read_text())
        dataset_doi = dataset_metadata.get("DatasetDOI")
        bids_version = dataset_metadata.get("BIDSVersion")
        if dataset_doi != EXPECTED_DATASET_DOI:
            metadata_errors.append(f"DatasetDOI mismatch: expected {EXPECTED_DATASET_DOI!r}, found {dataset_doi!r}")
        if bids_version != EXPECTED_BIDS_VERSION:
            metadata_errors.append(f"BIDSVersion mismatch: expected {EXPECTED_BIDS_VERSION!r}, found {bids_version!r}")
    except Exception as exc:
        metadata_errors.append(f"dataset_description.json unreadable or invalid: {type(exc).__name__}: {exc}")
    dataset_identity_ok = not metadata_errors
    rows = []
    errors = list(metadata_errors)
    groups = defaultdict(list)
    seen = set()

    for path in files:
        rel = str(path.relative_to(root))
        m = NAME_RE.match(path.name)
        row = {"bold": rel, "status": "ERROR"}
        if not m:
            row["error"] = "Unexpected BIDS BOLD filename"
            errors.append(f"{rel}: {row['error']}")
            rows.append(row)
            continue
        sub, ses, task, run = m.groups()
        key = (sub, ses, task, run)
        row.update(subject=sub, session=ses, task=task, run=run)
        if key in seen:
            row["error"] = "Duplicate BIDS entity key"
            errors.append(f"{key}: duplicate entity key")
            rows.append(row)
            continue
        seen.add(key)
        groups[sub].append(row)
        try:
            meta = inspect_nifti(path)
            row.update(meta)
            problems = []
            if len(meta["shape"]) != 4:
                problems.append("not a 4-D BOLD image")
            if len(meta["zooms"]) < 4 or any(x <= 0 for x in meta["zooms"][:4]):
                problems.append("invalid voxel/time zooms")
            if meta["qform_code"] == 0 and meta["sform_code"] == 0:
                problems.append("both qform and sform codes are zero")
            if meta["qform_code"] > 0 and meta["sform_code"] > 0:
                if meta["qform_sform_max_abs_delta"] > affine_tolerance:
                    problems.append("coded qform and sform disagree beyond tolerance")
            if not all(x in ("L", "R", "A", "P", "S", "I") for x in meta["orientation"]):
                problems.append("invalid orientation codes")
            row["error"] = "; ".join(problems) if problems else ""
            row["status"] = "ERROR" if problems else "PASS_HEADER"
            if problems:
                errors.append(f"{key}: {row['error']}")
        except Exception as exc:
            row["error"] = f"{type(exc).__name__}: {exc}"
            errors.append(f"{key}: {row['error']}")
        rows.append(row)

    # ds005684 v1.0.1 has one run per session: ses-01/run-01 through
    # ses-04/run-04. Count-only checks are insufficient because a malformed
    # inventory could otherwise substitute a wrong session/run pair and pass.
    expected_pairs = {(f"{i:02d}", f"{i:02d}") for i in range(1, expected_runs_per_subject + 1)}
    subject_results = []
    for sub, items in sorted(groups.items()):
        observed_pairs = {(item.get("session"), item.get("run")) for item in items}
        missing_pairs = sorted(expected_pairs - observed_pairs)
        unexpected_pairs = sorted(observed_pairs - expected_pairs)
        mismatches = []
        if missing_pairs:
            mismatches.append({"run": None, "reasons": [f"missing_session_run_pairs:{missing_pairs}"]})
        if unexpected_pairs:
            mismatches.append({"run": None, "reasons": [f"unexpected_session_run_pairs:{unexpected_pairs}"]})

        # Runs within a participant must share a voxel-to-world grid for direct
        # voxelwise run-wise decoding without an explicit validated transform.
        valid_items = [item for item in items if "affine" in item]
        reference = valid_items[0] if valid_items else None
        for item in valid_items[1:]:
            reasons = []
            if item.get("shape") != reference.get("shape"):
                reasons.append("shape")
            if item.get("zooms", [])[:3] != reference.get("zooms", [])[:3]:
                reasons.append("voxel_sizes")
            ref_tr = reference.get("tr_seconds")
            item_tr = item.get("tr_seconds")
            if ref_tr is None or item_tr is None or abs(item_tr - ref_tr) > 1e-6:
                reasons.append("temporal_resolution")
            if matrix_max_abs_delta(item.get("affine"), reference.get("affine")) > affine_tolerance:
                reasons.append("affine")
            if item.get("orientation") != reference.get("orientation"):
                reasons.append("orientation")
            if reasons:
                mismatches.append({"run": item.get("run"), "reasons": reasons})
        if len(items) != expected_runs_per_subject:
            mismatches.append({"run": None, "reasons": [f"expected_{expected_runs_per_subject}_runs_found_{len(items)}"]})
        subject_results.append({
            "subject": sub,
            "runs_checked": len(items),
            "expected_runs": expected_runs_per_subject,
            "observed_session_run_pairs": sorted([list(x) for x in observed_pairs]),
            "missing_session_run_pairs": [list(x) for x in missing_pairs],
            "unexpected_session_run_pairs": [list(x) for x in unexpected_pairs],
            "within_subject_grid_consistent": not mismatches and reference is not None and len(valid_items) == len(items),
            "reference_run": reference.get("run") if reference else None,
            "mismatches": mismatches,
        })

    run_count_ok = len(files) == expected_runs
    subject_count_ok = len(groups) == expected_subjects
    session_run_inventory_ok = all(
        set((item.get("session"), item.get("run")) for item in items) == expected_pairs
        and len(items) == expected_runs_per_subject
        for items in groups.values()
    ) and subject_count_ok
    all_subjects_consistent = all(x["within_subject_grid_consistent"] for x in subject_results)
    all_headers_pass = len(rows) == expected_runs and all(x.get("status") == "PASS_HEADER" for x in rows)
    status = "PASS" if dataset_identity_ok and run_count_ok and subject_count_ok and session_run_inventory_ok and all_subjects_consistent and all_headers_pass else "BLOCKED"
    return {
        "audit_id": "IR12-GEOMETRY-HEADER-001",
        "dataset": "OpenNeuro ds005684 v1.0.1",
        "dataset_description": {"DatasetDOI": dataset_doi, "BIDSVersion": bids_version},
        "source_commit": "87ac231ed1d282d5e1e5d1bd7d210e65ae1152a0",
        "status": status,
        "started_or_completed_at_utc": datetime.now(timezone.utc).isoformat(),
        "root": str(root),
        "expected_runs": expected_runs,
        "observed_runs": len(files),
        "subjects_observed": len(groups),
        "subject_count_expected": expected_subjects,
        "expected_runs_per_subject": expected_runs_per_subject,
        "affine_tolerance": affine_tolerance,
        "checks": {
            "pinned_dataset_identity": dataset_identity_ok,
            "complete_run_inventory": run_count_ok,
            "expected_subject_count": subject_count_ok,
            "exact_session_run_inventory": session_run_inventory_ok,
            "all_headers_pass": all_headers_pass,
            "within_subject_grid_consistency": all_subjects_consistent,
            "across_subject_affine_identity_required": False,
        },
        "interpretation": (
            "Across-participant affine equality is not required for participant-level decoding "
            "followed by group inference on scalar metrics. The critical direct-comparison "
            "requirement is within-participant run-grid consistency, unless a separately "
            "validated transform is applied."
        ),
        "errors": errors,
        "subjects": subject_results,
        "runs": rows,
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--bids-root", required=True, type=Path)
    ap.add_argument("--out-dir", required=True, type=Path)
    ap.add_argument("--expected-runs", type=int, default=EXPECTED_RUNS)
    ap.add_argument("--affine-tolerance", type=float, default=1e-4)
    ap.add_argument("--expected-subjects", type=int, default=35)
    ap.add_argument("--expected-runs-per-subject", type=int, default=4)
    args = ap.parse_args()
    result = audit(args.bids_root, args.expected_runs, args.affine_tolerance, args.expected_subjects, args.expected_runs_per_subject)
    out = args.out_dir
    out.mkdir(parents=True, exist_ok=True)
    (out / "geometry-audit.json").write_text(json.dumps(result, indent=2) + "\n")
    with (out / "geometry-run-audit.csv").open("w", newline="") as f:
        fields = sorted({k for row in result["runs"] for k in row})
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(result["runs"])
    (out / "geometry-subject-audit.json").write_text(json.dumps(result["subjects"], indent=2) + "\n")
    print(json.dumps({k: result[k] for k in ("status", "observed_runs", "subjects_observed", "checks", "errors")}, indent=2))
    return 0 if result["status"] == "PASS" else 2


if __name__ == "__main__":
    raise SystemExit(main())
