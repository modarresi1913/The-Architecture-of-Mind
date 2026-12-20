#!/usr/bin/env python3
"""Outcome-blind QC summary for the sub-01 SPM preprocessing pilot."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

import nibabel as nib
import numpy as np

EXPECTED_VOLUMES = 832
# SPM12 writes the requested MNI bounding box on a 2-mm grid. The z extent
# [-70, 85] spans 155 mm, so SPM's inclusive grid contains 79 samples.
EXPECTED_SHAPE = (79, 95, 79)
EXPECTED_VOXELS = (2.0, 2.0, 2.0)


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def inspect_run(run_dir: Path, run: int) -> dict:
    images = sorted(run_dir.glob("swar*.nii"))
    if len(images) != EXPECTED_VOLUMES:
        raise ValueError(f"Run {run}: expected {EXPECTED_VOLUMES} smoothed volumes, found {len(images)}")
    sample_paths = [images[0], images[-1]]
    sample = []
    for p in sample_paths:
        img = nib.load(str(p))
        shape = tuple(int(x) for x in img.shape)
        zooms = tuple(float(x) for x in img.header.get_zooms()[:3])
        if shape != EXPECTED_SHAPE:
            raise ValueError(f"{p}: expected shape {EXPECTED_SHAPE}, found {shape}")
        if any(abs(a - b) > 1e-6 for a, b in zip(zooms, EXPECTED_VOXELS)):
            raise ValueError(f"{p}: expected 2-mm voxels, found {zooms}")
        sample.append({
            "file": p.name,
            "shape": list(shape),
            "voxel_sizes_mm": list(zooms),
            "affine": np.asarray(img.affine, dtype=float).tolist(),
            "bytes": p.stat().st_size,
            "sha256": sha256(p),
        })
    rp_files = sorted(run_dir.glob("rp_*.txt"))
    if len(rp_files) != 1:
        raise ValueError(f"Run {run}: expected one motion file, found {[p.name for p in rp_files]}")
    motion = np.loadtxt(rp_files[0])
    if motion.shape != (EXPECTED_VOLUMES, 6):
        raise ValueError(f"{rp_files[0]}: expected {(EXPECTED_VOLUMES, 6)}, found {motion.shape}")
    return {
        "run": run,
        "smoothed_volumes": len(images),
        "sample_images": sample,
        "motion_file": rp_files[0].name,
        "motion_sha256": sha256(rp_files[0]),
        "motion_rows": int(motion.shape[0]),
        "motion_columns": int(motion.shape[1]),
        "max_abs_translation_mm": [float(x) for x in np.max(np.abs(motion[:, :3]), axis=0)],
        "max_abs_rotation_radians": [float(x) for x in np.max(np.abs(motion[:, 3:]), axis=0)],
        "mean_framewise_translation_mm": float(np.mean(np.sum(np.abs(np.diff(motion[:, :3], axis=0)), axis=1))),
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--work-root", required=True, type=Path)
    ap.add_argument("--out", required=True, type=Path)
    args = ap.parse_args()
    runs = [inspect_run(args.work_root / "EPIs" / str(r), r) for r in range(1, 5)]
    mask_path = args.work_root / "3D" / "wBrainmask.nii"
    if not mask_path.is_file():
        raise FileNotFoundError(mask_path)
    mask_img = nib.load(str(mask_path))
    mask = np.asanyarray(mask_img.dataobj)
    mask_voxels = int(np.count_nonzero(mask))
    if mask_voxels < 1000:
        raise ValueError(f"Anatomical mask unexpectedly small: {mask_voxels} voxels")
    affines = [np.asarray(r["sample_images"][0]["affine"], dtype=float) for r in runs]
    cross_run_affine_delta = max(
        float(np.max(np.abs(a - affines[0]))) for a in affines[1:]
    )
    if cross_run_affine_delta > 1e-4:
        raise ValueError(f"Normalized run grids differ: max affine delta {cross_run_affine_delta}")
    result = {
        "status": "PASS",
        "subject": "sub-01",
        "pipeline": "SPM12 r7771 patched for GNU Octave; independent execution of pinned source settings",
        "spm_preprocessing_script": "experiments/replication/spm_preprocess_sub01_octave.m",
        "runs": runs,
        "anatomical_mask": {
            "file": str(mask_path),
            "shape": list(mask_img.shape),
            "voxel_sizes_mm": [float(x) for x in mask_img.header.get_zooms()[:3]],
            "nonzero_voxels": mask_voxels,
            "sha256": sha256(mask_path),
        },
        "normalized_cross_run_grid_max_affine_delta_mm": cross_run_affine_delta,
        "outcome_blind": True,
        "interpretation": "Preprocessing and QC only. No GLM, decoding, RSA, or neural outcome analysis was run.",
    }
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({
        "status": result["status"],
        "runs": len(runs),
        "volumes_per_run": EXPECTED_VOLUMES,
        "mask_voxels": mask_voxels,
        "cross_run_affine_delta_mm": cross_run_affine_delta,
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
