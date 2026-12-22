#!/usr/bin/env python3
"""Outcome-blind, full-series and full-payload QC for one SPM subject.

Every smoothed NIfTI header and every voxel payload is read. The audit checks
spatial geometry, finite voxel values, intensity summaries, and motion files.
It does not establish that preprocessing choices are scientifically optimal.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

import nibabel as nib
import numpy as np

EXPECTED_VOLUMES = 832
EXPECTED_SHAPE = (79, 95, 79)
EXPECTED_VOXELS = (2.0, 2.0, 2.0)
# SPM12 r7771 spm_get_matdim.m forces canonical orientation (negative x).
# Derived from bb=[-78 -112 -70; 78 76 85] and vox=[2 2 2].
EXPECTED_AFFINE = np.array([
    [-2.0, 0.0, 0.0, 78.0],
    [0.0, 2.0, 0.0, -112.0],
    [0.0, 0.0, 2.0, -70.0],
    [0.0, 0.0, 0.0, 1.0],
])
EXPECTED_MASK_SHAPE = (157, 189, 156)
EXPECTED_MASK_AFFINE = np.array([
    [-1.0, 0.0, 0.0, 78.0],
    [0.0, 1.0, 0.0, -112.0],
    [0.0, 0.0, 1.0, -70.0],
    [0.0, 0.0, 0.0, 1.0],
])
AFFINE_ATOL = 1e-4
FD_ROTATION_RADIUS_MM = 50.0
SPM_PREPROCESSING_SCRIPT = "experiments/replication/spm_preprocess_subject_octave.m"
EXPECTED_DATASET_SOURCE_COMMIT = "87ac231ed1d282d5e1e5d1bd7d210e65ae1152a0"
EXPECTED_DATASET_LABEL = "OpenNeuro ds005684 v1.0.1"


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def validate_input_manifest(path: Path, expected_subject: str | None = None) -> dict:
    """Fail closed unless subject identity and all four BIDS slice-1 timings agree."""
    if not path.is_file():
        raise FileNotFoundError(f"Missing preprocessing input manifest: {path}")
    manifest = json.loads(path.read_text(encoding="utf-8"))
    if expected_subject is not None and manifest.get("subject") != f"sub-{expected_subject}":
        raise ValueError(
            f"Input manifest subject {manifest.get('subject')!r} does not match "
            f"requested sub-{expected_subject}"
        )
    if manifest.get("dataset") != EXPECTED_DATASET_LABEL:
        raise ValueError(f"Input manifest dataset must be {EXPECTED_DATASET_LABEL!r}")
    if manifest.get("preprocessing_source_commit") != EXPECTED_DATASET_SOURCE_COMMIT:
        raise ValueError("Input manifest does not identify the pinned OpenNeuro v1.0.1 source commit")
    runs = manifest.get("runs", [])
    if len(runs) != 4:
        raise ValueError(f"Expected four run timing records in {path}, found {len(runs)}")
    records = []
    for run_index, run_data in enumerate(runs, start=1):
        timing = run_data.get("slice_timing", {})
        times = timing.get("slice_timing_ms", [])
        if len(times) != 45:
            raise ValueError(f"Run {run_index}: expected 45 BIDS slice times, found {len(times)}")
        try:
            values = np.asarray(times, dtype=float)
            reference = float(timing["spm_reference_time_ms"])
            reference_index = int(timing["spm_reference_slice_index"])
        except (KeyError, TypeError, ValueError) as exc:
            raise ValueError(f"Run {run_index}: incomplete or invalid SPM timing metadata") from exc
        if not np.all(np.isfinite(values)) or not np.isfinite(reference):
            raise ValueError(f"Run {run_index}: non-finite slice timing metadata")
        if reference_index != 1:
            raise ValueError(f"Run {run_index}: SPM reference slice must be 1")
        if abs(reference - float(values[0])) > 1e-6:
            raise ValueError(
                f"Run {run_index}: SPM reference time {reference} ms does not equal "
                f"BIDS slice-1 time {values[0]} ms"
            )
        records.append({
            "run": run_index,
            "reference_slice_index": reference_index,
            "reference_time_ms": reference,
            "bids_slice_1_time_ms": float(values[0]),
        })
    return {
        "status": "PASS",
        "manifest": str(path),
        "runs_validated": len(records),
        "reference_policy": "SPM reference slice 1 at its actual BIDS acquisition time",
        "dataset": EXPECTED_DATASET_LABEL,
        "dataset_source_commit": EXPECTED_DATASET_SOURCE_COMMIT,
        "runs": records,
    }


def validate_image_header(path: Path) -> tuple[np.ndarray, dict]:
    """Open one image and validate its complete spatial header/grid."""
    img = nib.load(str(path))
    shape = tuple(int(x) for x in img.shape)
    zooms = tuple(float(x) for x in img.header.get_zooms()[:3])
    affine = np.asarray(img.affine, dtype=float)
    if shape != EXPECTED_SHAPE:
        raise ValueError(f"{path}: expected shape {EXPECTED_SHAPE}, found {shape}")
    if len(zooms) != 3 or not np.all(np.isfinite(zooms)):
        raise ValueError(f"{path}: invalid voxel sizes {zooms}")
    if not np.allclose(zooms, EXPECTED_VOXELS, rtol=0, atol=1e-6):
        raise ValueError(f"{path}: expected 2-mm voxels, found {zooms}")
    if affine.shape != (4, 4) or not np.all(np.isfinite(affine)):
        raise ValueError(f"{path}: invalid/non-finite affine")
    if abs(float(np.linalg.det(affine[:3, :3]))) < 1e-8:
        raise ValueError(f"{path}: singular spatial affine")
    if not np.allclose(affine, EXPECTED_AFFINE, rtol=0, atol=AFFINE_ATOL):
        delta = float(np.max(np.abs(affine - EXPECTED_AFFINE)))
        raise ValueError(
            f"{path}: affine does not match the declared SPM MNI grid "
            f"(max absolute delta {delta}; expected {EXPECTED_AFFINE.tolist()}, found {affine.tolist()})"
        )
    # Read the complete voxel payload; header validity alone cannot detect
    # corrupt payloads or non-finite floating-point image values.
    data = np.asanyarray(img.dataobj)
    if data.shape != EXPECTED_SHAPE:
        raise ValueError(f"{path}: voxel payload shape {data.shape} differs from header {EXPECTED_SHAPE}")
    if not bool(np.all(np.isfinite(data))):
        raise ValueError(f"{path}: voxel payload contains NaN or infinite values")
    return affine, {
        "file": path.name,
        "shape": list(shape),
        "voxel_sizes_mm": list(zooms),
        "affine": affine.tolist(),
        "bytes": path.stat().st_size,
        "voxel_payload_validation": "all voxel values read and finite",
        "voxel_count": int(data.size),
        "nonzero_voxels": int(np.count_nonzero(data)),
        "intensity_min": float(np.min(data)),
        "intensity_max": float(np.max(data)),
        "intensity_mean": float(np.mean(data, dtype=np.float64)),
    }


def power_framewise_displacement(motion: np.ndarray) -> np.ndarray:
    """Power FD (mm): translation differences + 50-mm radius * rotation diffs."""
    motion = np.asarray(motion, dtype=float)
    if motion.ndim != 2 or motion.shape[1] != 6:
        raise ValueError(f"Expected motion matrix with 6 columns, found {motion.shape}")
    if motion.shape[0] < 2:
        raise ValueError("At least two motion rows are required for FD")
    if not np.all(np.isfinite(motion)):
        raise ValueError("Motion parameters contain NaN or infinite values")
    delta = np.abs(np.diff(motion, axis=0))
    return np.sum(delta[:, :3], axis=1) + FD_ROTATION_RADIUS_MM * np.sum(delta[:, 3:], axis=1)


def expected_smoothed_volume_names() -> list[str]:
    """Exact retained-volume filenames; count alone cannot detect an omitted index."""
    return [f"swar{volume:04d}.nii" for volume in range(31, 863)]


def inspect_run(run_dir: Path, run: int) -> dict:
    expected_names = expected_smoothed_volume_names()
    expected_set = set(expected_names)
    actual_names = sorted(path.name for path in run_dir.glob("swar*.nii"))
    if actual_names != expected_names:
        actual_set = set(actual_names)
        missing = sorted(expected_set - actual_set)
        unexpected = sorted(actual_set - expected_set)
        raise ValueError(
            f"Run {run}: smoothed-volume sequence mismatch; "
            f"expected exact retained indices 0031-0862 ({EXPECTED_VOLUMES} files), "
            f"found {len(actual_names)}; missing={missing[:10]}, unexpected={unexpected[:10]}"
        )
    images = [run_dir / name for name in expected_names]

    reference_affine = None
    first_record = last_record = None
    max_affine_delta = 0.0
    # Inspect every header and read every voxel payload, not just first/last files.
    for index, path in enumerate(images):
        affine, record = validate_image_header(path)
        if reference_affine is None:
            reference_affine = affine
            first_record = record
        else:
            delta = float(np.max(np.abs(affine - reference_affine)))
            max_affine_delta = max(max_affine_delta, delta)
            if delta > AFFINE_ATOL:
                raise ValueError(f"{path}: affine differs from run reference by {delta}")
        if index == len(images) - 1:
            last_record = record

    rp_files = sorted(run_dir.glob("rp_*.txt"))
    if len(rp_files) != 1:
        raise ValueError(f"Run {run}: expected one motion file, found {[p.name for p in rp_files]}")
    motion = np.loadtxt(rp_files[0], dtype=float, ndmin=2)
    if motion.shape != (EXPECTED_VOLUMES, 6):
        raise ValueError(f"{rp_files[0]}: expected {(EXPECTED_VOLUMES, 6)}, found {motion.shape}")
    if not np.all(np.isfinite(motion)):
        raise ValueError(f"{rp_files[0]}: motion parameters contain NaN or infinite values")
    fd = power_framewise_displacement(motion)
    return {
        "run": run,
        "smoothed_volumes": len(images),
        "smoothed_volume_index_range": [31, 862],
        "smoothed_volume_sequence": "exact filenames swar0031.nii through swar0862.nii",
        "image_header_validation": "all 832 headers opened and checked",
        "voxel_payload_validation": "all voxel values read and checked for finiteness",
        "first_image": first_record,
        "last_image": last_record,
        "max_within_run_affine_delta": max_affine_delta,
        "motion_file": rp_files[0].name,
        "motion_sha256": sha256(rp_files[0]),
        "motion_rows": int(motion.shape[0]),
        "motion_columns": int(motion.shape[1]),
        "motion_all_finite": True,
        "max_abs_translation_mm": [float(x) for x in np.max(np.abs(motion[:, :3]), axis=0)],
        "max_abs_rotation_radians": [float(x) for x in np.max(np.abs(motion[:, 3:]), axis=0)],
        "framewise_displacement": {
            "definition": "Power FD = sum(abs(delta translations)) + 50 mm * sum(abs(delta rotations in radians))",
            "rotation_radius_mm": FD_ROTATION_RADIUS_MM,
            "n_frames": int(fd.size),
            "mean_mm": float(np.mean(fd)),
            "median_mm": float(np.median(fd)),
            "max_mm": float(np.max(fd)),
            "n_gt_0_5mm": int(np.count_nonzero(fd > 0.5)),
            "n_gt_1mm": int(np.count_nonzero(fd > 1.0)),
        },
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--work-root", required=True, type=Path)
    ap.add_argument("--out", required=True, type=Path)
    ap.add_argument("--subject", default="01", help="BIDS subject label without sub- (default: 01)")
    args = ap.parse_args()
    if not args.subject.isdigit() or len(args.subject) != 2:
        ap.error("--subject must be a two-digit BIDS subject label, e.g. 01 or 07")
    timing_qc = validate_input_manifest(
        args.work_root / "input-manifest.json", expected_subject=args.subject
    )
    runs = [inspect_run(args.work_root / "EPIs" / str(r), r) for r in range(1, 5)]

    affines = [np.asarray(r["first_image"]["affine"], dtype=float) for r in runs]
    cross_run_affine_delta = max(
        float(np.max(np.abs(a - affines[0]))) for a in affines[1:]
    )
    if cross_run_affine_delta > AFFINE_ATOL:
        raise ValueError(f"Normalized run grids differ: max affine delta {cross_run_affine_delta}")

    # The anatomical mask is produced at 1-mm resolution, whereas normalized
    # EPI volumes are 2-mm. Validate it independently; do not compare grids.
    mask_path = args.work_root / "3D" / "wBrainmask.nii"
    if not mask_path.is_file():
        raise FileNotFoundError(mask_path)
    mask_img = nib.load(str(mask_path))
    mask_affine = np.asarray(mask_img.affine, dtype=float)
    mask_zooms = tuple(float(x) for x in mask_img.header.get_zooms()[:3])
    if tuple(int(x) for x in mask_img.shape) != EXPECTED_MASK_SHAPE:
        raise ValueError(f"Anatomical mask expected shape {EXPECTED_MASK_SHAPE}, found {mask_img.shape}")
    if not np.all(np.isfinite(mask_affine)):
        raise ValueError("Anatomical mask has non-finite affine")
    if not np.allclose(mask_affine, EXPECTED_MASK_AFFINE, rtol=0, atol=AFFINE_ATOL):
        delta = float(np.max(np.abs(mask_affine - EXPECTED_MASK_AFFINE)))
        raise ValueError(f"Anatomical mask affine differs from declared 1-mm SPM MNI grid by {delta}")
    if not np.all(np.isfinite(mask_zooms)) or not np.allclose(mask_zooms, (1, 1, 1), atol=1e-6, rtol=0):
        raise ValueError(f"Expected 1-mm anatomical mask, found voxel sizes {mask_zooms}")
    mask = np.asanyarray(mask_img.dataobj)
    if not np.all(np.isfinite(mask)):
        raise ValueError("Anatomical mask contains NaN or infinite values")
    mask_voxels = int(np.count_nonzero(mask))
    if mask_voxels < 1000:
        raise ValueError(f"Anatomical mask unexpectedly small: {mask_voxels} voxels")

    result = {
        "status": "PASS",
        "subject": f"sub-{args.subject}",
        "pipeline": "SPM12 r7771 patched for GNU Octave; independent execution of pinned source settings",
        "spm_preprocessing_script": SPM_PREPROCESSING_SCRIPT,
        "runs": runs,
        "input_manifest_timing_qc": timing_qc,
        "anatomical_mask": {
            "file": str(mask_path),
            "shape": list(mask_img.shape),
            "voxel_sizes_mm": list(mask_zooms),
            "nonzero_voxels": mask_voxels,
            "sha256": sha256(mask_path),
            "affine": mask_affine.tolist(),
            "grid_note": "1-mm anatomical grid; exact SPM canonical orientation and bounding-box affine validated separately from 2-mm EPI grid",
        },
        "normalized_cross_run_grid_max_affine_delta": cross_run_affine_delta,
        "qc_scope": "All 3,328 smoothed-volume headers and complete voxel payloads, plus all 4 motion matrices.",
        "outcome_blind": True,
        "interpretation": "Preprocessing and data-integrity QC only. No GLM, decoding, RSA, or neural outcome analysis was run.",
    }
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({
        "status": result["status"],
        "runs": len(runs),
        "volumes_per_run": EXPECTED_VOLUMES,
        "total_image_headers_checked": len(runs) * EXPECTED_VOLUMES,
        "mask_voxels": mask_voxels,
        "cross_run_affine_delta": cross_run_affine_delta,
        "mean_fd_mm_by_run": [r["framewise_displacement"]["mean_mm"] for r in runs],
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
