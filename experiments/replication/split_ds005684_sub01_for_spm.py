#!/usr/bin/env python3
"""Prepare one subject's BIDS BOLD/T1 files for the pinned SPM12 preprocessing pipeline.

Only acquisition data are read. The first 30 BOLD volumes are discarded exactly
once, and retained volumes are written as 3-D NIfTI files numbered 0031..0862
to match the upstream SPM preprocessing script's file convention.
"""
from __future__ import annotations

import argparse
import gzip
import hashlib
import json
import shutil
from pathlib import Path

import nibabel as nib
import numpy as np

EXPECTED_SHAPE = (70, 70, 45, 862)
EXPECTED_TR = 1.0
N_DISCARD = 30
N_VOLUMES = 862
EXPECTED_TIMING_RANKS = [1, 9, 2, 10, 3, 11, 4, 12, 5, 13, 6, 14, 7, 15, 8] * 3


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def decompress_gzip(src: Path, dst: Path) -> None:
    with gzip.open(src, "rb") as fsrc, dst.open("wb") as fdst:
        shutil.copyfileobj(fsrc, fdst, length=8 * 1024 * 1024)


def check_slice_timing(json_path: Path) -> dict:
    """Validate BIDS multiband timing and export SPM's per-slice times in ms.

    SPM accepts either a permutation of slice indices or a vector of acquisition
    times in milliseconds. Multiband data have tied slice times, so the latter
    representation is required; a repeated 15-element rank pattern is not a
    valid 45-slice acquisition-order permutation.
    """
    meta = json.loads(json_path.read_text(encoding="utf-8"))
    times = meta.get("SliceTiming")
    if not isinstance(times, list) or len(times) != 45:
        raise ValueError(f"Expected 45 SliceTiming values in {json_path}")
    times = [float(x) for x in times]
    unique = sorted(set(times))
    if len(unique) != 15:
        raise ValueError(
            f"Expected 15 distinct multiband acquisition times for MB=3; found {len(unique)}"
        )
    counts = [times.count(t) for t in unique]
    if counts != [3] * 15:
        raise ValueError(f"Expected exactly 3 slices at each multiband time; found {counts}")
    ranks = [unique.index(x) + 1 for x in times]
    if ranks != EXPECTED_TIMING_RANKS:
        raise ValueError(
            "BIDS SliceTiming ranks do not match the pinned source acquisition pattern: "
            f"observed={ranks}, expected={EXPECTED_TIMING_RANKS}"
        )
    if int(meta.get("MultibandAccelerationFactor", 0)) != 3:
        raise ValueError("Expected MultibandAccelerationFactor=3")
    tr = float(meta.get("RepetitionTime", -1))
    if abs(tr - EXPECTED_TR) > 1e-8:
        raise ValueError("Expected TR=1.0 s")
    if min(times) < 0 or max(times) >= tr:
        raise ValueError("SliceTiming values must lie within [0, TR)")
    # The deposited source config sets referenceSlice=1. Preserve that intent\n    # using the actual BIDS acquisition time of slice 1, not the median slice.\n    reference_time_ms = times[0] * 1000.0
    return {
        "tr_seconds": tr,
        "n_slices": len(times),
        "multiband_factor": 3,
        "unique_slice_times_seconds": unique,
        "slice_timing_ms": [x * 1000.0 for x in times],
        "spm_input_mode": "per-slice acquisition times in milliseconds",
        "spm_reference_slice_index": 1,\n        "spm_reference_time_ms": reference_time_ms,
        "slice_timing_ranks_match_source": True,
    }


def split_run(bids_root: Path, work_root: Path, run: int, subject: str) -> dict:
    session = f"{run:02d}"
    func = bids_root / f"sub-{subject}" / f"ses-{session}" / "func"
    stem = f"sub-{subject}_ses-{session}_task-color_run-{session}"
    gz_path = func / f"{stem}_bold.nii.gz"
    json_path = func / f"{stem}_bold.json"
    events_path = func / f"{stem}_events.tsv"
    if not gz_path.is_file():
        raise FileNotFoundError(gz_path)
    if not json_path.is_file():
        raise FileNotFoundError(json_path)
    if not events_path.is_file():
        raise FileNotFoundError(events_path)

    # Preserve the event table before the large DataLad checkout is removed.
    # The downstream motion-aware design screen uses these exact pinned inputs.
    event_out = (
        work_root / "bids-events" / f"sub-{subject}" /
        f"ses-{session}" / "func" / events_path.name
    )
    event_out.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(events_path, event_out)
    event_hash = sha256(event_out)

    sidecar = check_slice_timing(json_path)
    raw_hash = sha256(gz_path)
    tmp_nii = work_root / f"raw-run-{run:02d}.nii"
    decompress_gzip(gz_path, tmp_nii)
    img = nib.load(str(tmp_nii), mmap=True)
    if tuple(img.shape) != EXPECTED_SHAPE:
        raise ValueError(f"{gz_path}: expected shape {EXPECTED_SHAPE}, found {img.shape}")
    zooms = img.header.get_zooms()
    if abs(float(zooms[3]) - EXPECTED_TR) > 1e-8:
        raise ValueError(f"{gz_path}: unexpected TR {zooms[3]}")

    out_dir = work_root / "EPIs" / str(run)
    out_dir.mkdir(parents=True, exist_ok=True)
    qform, qcode = img.get_qform(coded=True)
    sform, scode = img.get_sform(coded=True)
    affine = np.asarray(img.affine, dtype=float)

    written = 0
    for volume_number in range(N_DISCARD + 1, N_VOLUMES + 1):
        index = volume_number - 1
        data = np.asanyarray(img.dataobj[..., index])
        hdr = img.header.copy()
        hdr.set_data_shape(data.shape)
        hdr.set_zooms(zooms[:3])
        out = nib.Nifti1Image(data, affine, header=hdr)
        if qform is not None:
            out.set_qform(qform, code=int(qcode))
        if sform is not None:
            out.set_sform(sform, code=int(scode))
        out_path = out_dir / f"{volume_number:04d}.nii"
        nib.save(out, str(out_path))
        written += 1

    tmp_nii.unlink()
    return {
        "run": run,
        "input_file": str(gz_path),
        "input_sha256": raw_hash,
        "input_bytes": gz_path.stat().st_size,
        "shape": list(img.shape),
        "voxel_sizes_mm": [float(x) for x in zooms[:3]],
        "tr_seconds": float(zooms[3]),
        "discarded_volumes": N_DISCARD,
        "retained_volumes": written,
        "first_retained_volume": N_DISCARD + 1,
        "last_retained_volume": N_VOLUMES,
        "slice_timing": sidecar,
        "events_file": str(event_out),
        "events_sha256": event_hash,
        "output_directory": str(out_dir),
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--bids-root", required=True, type=Path)
    ap.add_argument("--work-root", required=True, type=Path)
    ap.add_argument("--subject", default="01", help="BIDS subject label without the sub- prefix (default: 01)")
    args = ap.parse_args()
    if not args.subject.isdigit() or len(args.subject) != 2:
        ap.error("--subject must be a two-digit BIDS subject label, e.g. 01 or 07")
    args.work_root.mkdir(parents=True, exist_ok=True)

    # Decompress the anatomical image once; SPM segmentation requires an uncompressed NIfTI.
    anat = args.bids_root / f"sub-{args.subject}" / "ses-01" / "anat" / f"sub-{args.subject}_ses-01_run-01_T1w.nii.gz"
    if not anat.is_file():
        raise FileNotFoundError(anat)
    t1_out = args.work_root / "3D" / "T1.nii"
    t1_out.parent.mkdir(parents=True, exist_ok=True)
    decompress_gzip(anat, t1_out)
    t1_img = nib.load(str(t1_out))
    if len(t1_img.shape) != 3:
        raise ValueError(f"Expected 3-D T1w, found shape {t1_img.shape}")

    runs = [split_run(args.bids_root, args.work_root, run, args.subject) for run in range(1, 5)]
    manifest = {
        "dataset": "OpenNeuro ds005684 v1.0.1",
        "subject": f"sub-{args.subject}",
        "preprocessing_source_commit": "87ac231ed1d282d5e1e5d1bd7d210e65ae1152a0",
        "t1w": {
            "input_file": str(anat),
            "input_sha256": sha256(anat),
            "input_bytes": anat.stat().st_size,
            "shape": list(t1_img.shape),
            "output_file": str(t1_out),
        },
        "runs": runs,
        "discard_rule": "Volumes 1-30 removed once; volumes 31-862 retained.",
    }
    out = args.work_root / "input-manifest.json"
    out.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({
        "subject": f"sub-{args.subject}",
        "runs": len(runs),
        "retained_volumes": sum(x["retained_volumes"] for x in runs),
        "slice_timing_matches_source": all(x["slice_timing"]["slice_timing_ranks_match_source"] for x in runs),
        "manifest": str(out),
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
