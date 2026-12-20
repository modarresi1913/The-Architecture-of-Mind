#!/usr/bin/env python3
"""Outcome-blind provenance/header audit for session-01 T1w inputs, ds005684 v1.0.1."""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
from pathlib import Path

import nibabel as nib
import numpy as np

EXPECTED_DOI = "doi:10.18112/openneuro.ds005684.v1.0.1"
EXPECTED_BIDS = "1.9.0"
EXPECTED_SUBJECTS = 35


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def inspect(path: Path, root: Path) -> dict:
    img = nib.load(str(path), mmap=True)
    hdr = img.header
    qform, qcode = hdr.get_qform(coded=True)
    sform, scode = hdr.get_sform(coded=True)
    affine = np.asarray(img.affine, dtype=float)
    shape = [int(x) for x in img.shape]
    zooms = [float(x) for x in hdr.get_zooms()]
    if len(shape) != 3:
        raise ValueError(f"{path}: expected 3-D T1w, got shape {shape}")
    if len(zooms) < 3 or any(x <= 0 for x in zooms[:3]):
        raise ValueError(f"{path}: invalid voxel sizes {zooms}")
    if int(qcode) == 0 and int(scode) == 0:
        raise ValueError(f"{path}: both qform and sform codes are zero")
    corners = np.array([
        [i, j, k, 1.0]
        for i in (0, max(shape[0] - 1, 0))
        for j in (0, max(shape[1] - 1, 0))
        for k in (0, max(shape[2] - 1, 0))
    ])
    world = (affine @ corners.T).T[:, :3]
    bounds = [[float(world[:, a].min()), float(world[:, a].max())] for a in range(3)]
    rel = str(path.relative_to(root))
    return {
        "subject": path.parts[-4],
        "session": path.parts[-3],
        "file": rel,
        "sha256": sha256(path),
        "bytes": path.stat().st_size,
        "shape": shape,
        "voxel_sizes_mm": zooms[:3],
        "datatype": str(hdr.get_data_dtype()),
        "orientation": list(nib.aff2axcodes(affine)),
        "qform_code": int(qcode),
        "sform_code": int(scode),
        "qform": np.asarray(qform).tolist() if qform is not None else None,
        "sform": np.asarray(sform).tolist() if sform is not None else None,
        "affine": affine.tolist(),
        "spatial_bounds_world": bounds,
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dataset-root", required=True, type=Path)
    ap.add_argument("--output-dir", required=True, type=Path)
    args = ap.parse_args()
    root = args.dataset_root.resolve()
    meta = json.loads((root / "dataset_description.json").read_text())
    if meta.get("DatasetDOI") != EXPECTED_DOI or meta.get("BIDSVersion") != EXPECTED_BIDS:
        raise SystemExit("Pinned dataset identity mismatch")

    rows = []
    errors = []
    for i in range(1, EXPECTED_SUBJECTS + 1):
        sub = f"sub-{i:02d}"
        ses = "ses-01"
        name = f"{sub}_ses-01_run-01_T1w.nii.gz"
        path = root / sub / ses / "anat" / name
        if not path.is_file():
            errors.append(f"Missing T1w: {path.relative_to(root)}")
            continue
        try:
            rows.append(inspect(path, root))
        except Exception as exc:
            errors.append(f"{path.relative_to(root)}: {type(exc).__name__}: {exc}")

    status = "PASS" if len(rows) == EXPECTED_SUBJECTS and not errors else "BLOCKED"
    args.output_dir.mkdir(parents=True, exist_ok=True)
    summary = {
        "audit_id": "IR12-T1W-PROVENANCE-001",
        "dataset": "OpenNeuro ds005684 v1.0.1",
        "dataset_commit": "87ac231ed1d282d5e1e5d1bd7d210e65ae1152a0",
        "dataset_identity": {"DatasetDOI": meta.get("DatasetDOI"), "BIDSVersion": meta.get("BIDSVersion")},
        "status": status,
        "t1w_policy": "Use the session-01 run-01 T1w image as the single anatomical reference per participant, matching the sub-01 preprocessing pilot.",
        "subjects_expected": EXPECTED_SUBJECTS,
        "t1w_files_audited": len(rows),
        "errors": errors,
        "files": rows,
        "outcome_blind": True,
        "interpretation": "Header/provenance only; no T1 voxel arrays or functional/neural outcomes were analyzed.",
    }
    (args.output_dir / "t1w-provenance.json").write_text(json.dumps(summary, indent=2) + "\n")
    with (args.output_dir / "t1w-provenance.csv").open("w", newline="") as f:
        fields = ["subject", "session", "file", "sha256", "bytes", "shape", "voxel_sizes_mm", "datatype", "orientation", "qform_code", "sform_code", "spatial_bounds_world"]
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        for row in rows:
            w.writerow({k: json.dumps(row[k]) if isinstance(row.get(k), (list, dict)) else row.get(k) for k in fields})
    with (args.output_dir / "t1w-sha256.txt").open("w") as f:
        for row in rows:
            f.write(f"{row['sha256']}  {row['file']}\n")
    print(json.dumps({"status": status, "t1w_files_audited": len(rows), "errors": errors}, indent=2))
    return 0 if status == "PASS" else 2


if __name__ == "__main__":
    raise SystemExit(main())
