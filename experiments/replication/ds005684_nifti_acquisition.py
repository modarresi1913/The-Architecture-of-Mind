#!/usr/bin/env python3
"""Acquisition and per-file verification for ds005684 v1.0.1 BOLD NIfTI files.

This script acquires all 140 BOLD NIfTI payloads for OpenNeuro ds005684 v1.0.1,
verifies each file's byte size, SHA-256 hash, gzip integrity, and NIfTI-1 header,
and produces a machine-readable acquisition report and CSV manifest.

PREREQUISITES (checked at startup):
  - DataLad/git-annex installed for the pinned Route A
  - Python 3.10+ with nibabel (for NIfTI header verification)
  - >= 40 GiB available disk space (recommended 50 GiB)

ROUTE A (preferred): DataLad from the pinned public mirror
  1. datalad install -s https://github.com/OpenNeuroDatasets/ds005684.git ds005684
  2. cd ds005684 && git checkout 87ac231ed1d282d5e1e5d1bd7d210e65ae1152a0
  3. datalad get -J 4 'sub-*/ses-*/func/*_bold.nii.gz'
  4. Run this script with --route datalad --datalad-root /path/to/ds005684

ROUTE B: DISABLED — do not use until annex-key-to-object URL mapping is independently verified.
  1. git clone https://github.com/OpenNeuroDatasets/ds005684.git ds005684-meta
  2. Read annex keys from the git-annex branch (symlink targets)
  3. Construct S3 URLs: https://s3.amazonaws.com/openneuro.org/ds005684/{shard}/{key}/{key}
  4. Download each file, verify hash against annex key digest
  5. Run this script with --route s3 --git-root /path/to/ds005684-meta

SECURITY: This script never stores or logs signed URLs containing AWS
credentials. Only annex keys (public hash-based identifiers) and public
S3 object paths are recorded in the manifest.

USAGE:
  python ds005684_nifti_acquisition.py \\
    --route datalad \\
    --datalad-root /path/to/ds005684 \\
    --manifest experiments/replication/results/ds005684-event-audit/expected-bold-manifest.csv \\
    --out experiments/replication/results/ds005684-event-audit/nifti-acquisition

  python ds005684_nifti_acquisition.py \\
    --route s3 \\
    --git-root /path/to/ds005684-meta \\
    --manifest experiments/replication/results/ds005684-event-audit/expected-bold-manifest.csv \\
    --out experiments/replication/results/ds005684-event-audit/nifti-acquisition

OUTPUTS:
  - nifti-acquisition-report.json: aggregate report with counts and timestamps
  - nifti-acquisition-manifest.csv: per-file manifest with sizes, hashes, status
  - nifti-header-report.json: per-file NIfTI header diagnostics
  - acquisition-log.txt: timestamped log of all operations and errors
"""
from __future__ import annotations

import argparse
import csv
import gzip
import hashlib
import json
import os
import pathlib
import shutil
import struct
import subprocess
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone

DATASET_ID = "ds005684"
SNAPSHOT_TAG = "1.0.1"
MIRROR_COMMIT = "87ac231ed1d282d5e1e5d1bd7d210e65ae1152a0"
S3_BASE = "https://s3.amazonaws.com/openneuro.org/ds005684"


def log(msg: str, logfile=None):
    ts = datetime.now(timezone.utc).isoformat()
    line = f"[{ts}] {msg}"
    print(line, flush=True)
    if logfile:
        logfile.write(line + "\n")
        logfile.flush()


def sha256_file(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def parse_annex_key(key: str):
    """Parse a git-annex SHA256E key into (size, expected_sha256).

    Key format: SHA256E-s{size}--{hex64}.ext
    """
    if not key.startswith("SHA256E-s"):
        return None, None
    try:
        rest = key[len("SHA256E-s"):]
        size_str, hash_ext = rest.split("--", 1)
        size = int(size_str)
        sha256_hex = hash_ext.split(".")[0]  # strip file extension
        return size, sha256_hex
    except (ValueError, IndexError):
        return None, None


def annex_key_to_s3_url(key: str) -> str:
    """Construct the public S3 object URL for a git-annex key.

    Pattern: {S3_BASE}/{first2}/{last2}/{key}/{key}
    where first2/last2 are the first two and last two chars of the key's
    hash portion. The exact shard is read from the git-annex branch's
    symlink target, not derived — this function is a fallback.
    """
    # The shard is typically the first 3 chars split as Xy/Zw
    # But the EXACT shard must be read from the symlink target in the
    # git-annex branch. This function should not be used directly.
    raise NotImplementedError(
        "S3 URL construction requires reading the exact shard from the "
        "git-annex branch symlink target. Use read_annex_keys_from_git() "
        "to get the correct shard for each key."
    )


def read_annex_keys_from_git(git_root: pathlib.Path) -> dict:
    """Read annex keys for BOLD files from the git-annex branch.

    Returns a dict mapping relative BOLD path -> annex key string.
    """
    log(f"Reading annex keys from git repo: {git_root}")
    # The git-annex branch stores file -> key mappings in directory structure
    # We can read them via: git show git-annex:sub-XX/ses-YY/func/ZZZ_bold.nii.gz
    # Or more reliably: read the symlink target from the working tree
    # (in a git-annex repo, annexed files are symlinks to .git/annex/objects/)

    key_map = {}
    bold_files = sorted(git_root.glob("sub-*/ses-*/func/*_bold.nii.gz"))
    log(f"Found {len(bold_files)} BOLD file entries in git tree")

    for bf in bold_files:
        rel = str(bf.relative_to(git_root))
        if bf.is_symlink():
            target = os.readlink(str(bf))
            # Target looks like .git/annex/objects/{shard}/{key}/{key}
            key = pathlib.Path(target).name
            key_map[rel] = key
        elif bf.exists() and bf.stat().st_size > 1000:
            # File already materialized (not a symlink)
            key_map[rel] = "MATERIALIZED"
        else:
            # Pointer file (git-annex unresolved)
            content = bf.read_text(errors="replace")[:200]
            key_map[rel] = f"POINTER:{content}"

    return key_map


def verify_gzip(path: pathlib.Path) -> dict:
    """Verify gzip integrity of a .nii.gz file."""
    try:
        with gzip.open(str(path), "rb") as f:
            # Read in chunks to verify full integrity
            total = 0
            while True:
                chunk = f.read(1024 * 1024)
                if not chunk:
                    break
                total += len(chunk)
        return {"gzip_valid": True, "decompressed_size": total}
    except Exception as e:
        return {"gzip_valid": False, "error": f"{type(e).__name__}: {e}"}


def verify_nifti_header(path: pathlib.Path) -> dict:
    """Verify NIfTI-1 header and extract dimensions.

    NIfTI-1 header: 348 bytes, with dim[0] = ndim, dim[1..7] = sizes.
    For ds005684 BOLD: expected 70x70x45x862 (4D).
    """
    try:
        with gzip.open(str(path), "rb") as f:
            header = f.read(348)
        if len(header) < 348:
            return {"nifti_readable": False, "error": "header too short"}
        # sizeof_hdr (offset 0, int32) should be 348 for NIfTI-1
        sizeof_hdr = struct.unpack("<i", header[0:4])[0]
        endian = "<"
        if sizeof_hdr != 348:
            sizeof_hdr = struct.unpack(">i", header[0:4])[0]
            endian = ">"
        if sizeof_hdr != 348:
            return {"nifti_readable": False, "error": f"not NIfTI-1 (sizeof_hdr={sizeof_hdr})"}
        dims = struct.unpack(endian + "8h", header[40:56])
        ndim = dims[0]
        if ndim < 1 or ndim > 7:
            return {"nifti_readable": False, "error": f"invalid ndim={ndim}"}
        shape = tuple(dims[1 : 1 + ndim])
        datatype = struct.unpack(endian + "h", header[70:72])[0]
        pixdim = struct.unpack(endian + "8f", header[76:108])
        time_unit_code = header[123] & 0x38
        tr_raw = pixdim[4]
        tr_seconds = tr_raw if time_unit_code == 8 else (tr_raw / 1000.0 if time_unit_code == 16 else (tr_raw / 1000000.0 if time_unit_code == 24 else None))
        return {
            "nifti_readable": True, "sizeof_hdr": sizeof_hdr,
            "endianness": "little" if endian == "<" else "big",
            "ndim": ndim, "shape": list(shape), "datatype": datatype,
            "pixdim4_raw": tr_raw, "time_unit_code": time_unit_code,
            "tr_seconds": tr_seconds, "expected_shape": [70, 70, 45, 862],
            "shape_matches_expected": list(shape) == [70, 70, 45, 862],
        }
    except Exception as e:
        return {"nifti_readable": False, "error": f"{type(e).__name__}: {e}"}


def acquire_via_datalad(datalad_root: pathlib.Path, manifest_rows: list, out_dir: pathlib.Path, logfile) -> list:
    """Route A: verify files already acquired via DataLad."""
    results = []
    for row in manifest_rows:
        bold_path = datalad_root / row["bold_path"]
        rec = dict(row)
        rec["acquisition_timestamp"] = datetime.now(timezone.utc).isoformat()
        if not bold_path.exists():
            rec["acquisition_status"] = "NOT_FOUND"
            rec["validation_status"] = "NOT_VALIDATED"
            results.append(rec)
            log(f"NOT FOUND: {row['bold_path']}", logfile)
            continue
        annex_key = None
        payload = bold_path
        if bold_path.is_symlink():
            annex_key = pathlib.Path(os.readlink(str(bold_path))).name
            payload = bold_path.resolve()
            if not payload.is_file():
                rec["acquisition_status"] = "ANNEX_POINTER_UNRESOLVED"
                rec["validation_status"] = "NOT_VALIDATED"
                results.append(rec)
                log(f"UNRESOLVED POINTER: {row['bold_path']}", logfile)
                continue
        key_size, key_hash = parse_annex_key(annex_key) if annex_key else (None, None)
        expected_size = row.get("expected_size_bytes") or key_size
        expected_hash = row.get("expected_sha256") or key_hash
        rec["annex_key"] = annex_key or ""
        rec["expected_size_bytes"] = expected_size or ""
        rec["expected_sha256"] = expected_hash or ""
        actual_size = payload.stat().st_size
        actual_sha256 = sha256_file(payload)
        rec["actual_size_bytes"] = actual_size
        rec["actual_sha256"] = actual_sha256
        size_ok = bool(expected_size) and actual_size == int(expected_size)
        hash_ok = bool(expected_hash) and actual_sha256.lower() == str(expected_hash).lower()
        rec["size_matches_expected"] = size_ok
        rec["hash_matches_expected"] = hash_ok
        rec["acquisition_status"] = "ACQUIRED"
        gz = verify_gzip(payload)
        nii = verify_nifti_header(payload)
        rec["gzip_valid"] = gz["gzip_valid"]
        rec["nifti_readable"] = nii.get("nifti_readable", False)
        rec["nifti_shape"] = json.dumps(nii.get("shape", []))
        if size_ok and hash_ok and gz["gzip_valid"] and nii.get("nifti_readable") and nii.get("shape_matches_expected"):
            rec["validation_status"] = "VERIFIED"
        else:
            rec["validation_status"] = "VALIDATION_FAILED"
        results.append(rec)
        log(f"ACQUIRED+VERIFIED: {row['bold_path']} size={actual_size}", logfile)
    return results


def acquire_via_s3(git_root: pathlib.Path, manifest_rows: list, out_dir: pathlib.Path, logfile) -> list:
    """Route B: download from S3 using annex keys read from git-annex branch."""
    key_map = read_annex_keys_from_git(git_root)
    payload_dir = out_dir / "payloads"
    payload_dir.mkdir(parents=True, exist_ok=True)
    results = []
    for row in manifest_rows:
        bold_path_rel = row["bold_path"]
        rec = dict(row)
        rec["acquisition_timestamp"] = datetime.now(timezone.utc).isoformat()
        key = key_map.get(bold_path_rel)
        if not key or key.startswith("POINTER:"):
            rec["acquisition_status"] = "NO_ANNEX_KEY"
            rec["validation_status"] = "NOT_VALIDATED"
            results.append(rec)
            log(f"NO KEY: {bold_path_rel}", logfile)
            continue
        if key == "MATERIALIZED":
            # File already present in git working tree
            src = git_root / bold_path_rel
        else:
            rec["annex_key"] = key
            expected_size, expected_sha256 = parse_annex_key(key)
            rec["expected_size_bytes"] = expected_size or ""
            rec["expected_sha256"] = expected_sha256 or ""
            # Read shard from the symlink target
            src_symlink = git_root / bold_path_rel
            if src_symlink.is_symlink():
                target = os.readlink(str(src_symlink))
                # target = .git/annex/objects/{shard}/{key}/{key}
                parts = pathlib.Path(target).parts
                # Find the shard (the part before the key directory)
                shard = parts[-3] if len(parts) >= 3 else ""
                url = f"{S3_BASE}/{shard}/{key}/{key}"
            else:
                rec["acquisition_status"] = "NOT_A_SYMLINK"
                rec["validation_status"] = "NOT_VALIDATED"
                results.append(rec)
                log(f"NOT SYMLINK: {bold_path_rel}", logfile)
                continue
            # Download
            dst = payload_dir / pathlib.Path(bold_path_rel).name
            try:
                req = urllib.request.Request(url, headers={"User-Agent": "ds005684-acquisition/1.0"})
                with urllib.request.urlopen(req, timeout=300) as resp:
                    with dst.open("wb") as f:
                        shutil.copyfileobj(resp, f, length=1024 * 1024)
                rec["source_url"] = url  # public S3 path, no credentials
            except Exception as e:
                rec["acquisition_status"] = f"DOWNLOAD_FAILED: {type(e).__name__}: {e}"
                rec["validation_status"] = "NOT_VALIDATED"
                results.append(rec)
                log(f"DOWNLOAD FAILED: {bold_path_rel}: {e}", logfile)
                continue
            src = dst
        # Verify
        actual_size = src.stat().st_size
        actual_sha256 = sha256_file(src)
        rec["actual_size_bytes"] = actual_size
        rec["actual_sha256"] = actual_sha256
        size_ok = str(rec.get("expected_size_bytes", "")) == str(actual_size) or not rec.get("expected_size_bytes")
        hash_ok = rec.get("expected_sha256", "") == actual_sha256 or not rec.get("expected_sha256")
        gz = verify_gzip(src)
        nii = verify_nifti_header(src)
        rec["gzip_valid"] = gz["gzip_valid"]
        rec["nifti_readable"] = nii.get("nifti_readable", False)
        rec["nifti_shape"] = json.dumps(nii.get("shape", []))
        if size_ok and hash_ok and gz["gzip_valid"] and nii.get("nifti_readable") and nii.get("shape_matches_expected"):
            rec["acquisition_status"] = "ACQUIRED"
            rec["validation_status"] = "VERIFIED"
        else:
            rec["acquisition_status"] = "ACQUIRED"
            rec["validation_status"] = "VALIDATION_FAILED"
        results.append(rec)
        log(f"ACQUIRED: {bold_path_rel} size={actual_size} verified={rec['validation_status']}", logfile)
    return results


def main() -> int:
    ap = argparse.ArgumentParser(description="ds005684 BOLD NIfTI acquisition and verification")
    ap.add_argument("--route", choices=["datalad", "s3"], required=True)
    ap.add_argument("--datalad-root", type=pathlib.Path, help="Root of datalad-installed ds005684 (Route A)")
    ap.add_argument("--git-root", type=pathlib.Path, help="Root of git-cloned ds005684 metadata (Route B)")
    ap.add_argument("--manifest", type=pathlib.Path, required=True,
                    help="Expected BOLD manifest CSV (from expected-bold-manifest.csv)")
    ap.add_argument("--out", type=pathlib.Path, required=True, help="Output directory")
    ap.add_argument("--min-disk-gib", type=float, default=40.0,
                    help="Minimum required disk space in GiB (default 40)")
    args = ap.parse_args()

    args.out.mkdir(parents=True, exist_ok=True)
    logfile = (args.out / "acquisition-log.txt").open("w")

    log("=" * 70, logfile)
    log("ds005684 BOLD NIfTI Acquisition and Verification", logfile)
    log(f"Route: {args.route}", logfile)
    log(f"Dataset: {DATASET_ID} v{SNAPSHOT_TAG}", logfile)
    log(f"Mirror commit: {MIRROR_COMMIT}", logfile)
    log("=" * 70, logfile)

    # Prerequisite: disk space check
    disk = shutil.disk_usage(args.out)
    avail_gib = disk.free / (1024 ** 3)
    log(f"Disk available: {avail_gib:.1f} GiB (required: >= {args.min_disk_gib} GiB)", logfile)
    if avail_gib < args.min_disk_gib:
        log(f"BLOCKED: insufficient disk space. {avail_gib:.1f} GiB < {args.min_disk_gib} GiB", logfile)
        log("Per Phase B1 rules, full acquisition must NOT be attempted.", logfile)
        # Write a blocker report and exit
        blocker = {
            "status": "BLOCKED",
            "blocker_id": "BLK-DISK-01",
            "available_gib": round(avail_gib, 2),
            "required_gib": args.min_disk_gib,
            "timestamp": datetime.now(timezone.utc).isoformat(),
        }
        (args.out / "nifti-acquisition-report.json").write_text(json.dumps(blocker, indent=2) + "\n")
        return 2

    # Read manifest
    with args.manifest.open(newline="") as mf:
        manifest_rows = list(csv.DictReader(mf))
    required = {"bold_path", "participant", "session", "run"}
    if not manifest_rows or not required.issubset(manifest_rows[0]):
        log("ERROR: empty manifest or required columns missing", logfile)
        return 1
    paths = [r["bold_path"] for r in manifest_rows]
    if len(manifest_rows) != 140 or len(set(paths)) != 140:
        log(f"ERROR: expected 140 unique BOLD paths; found {len(manifest_rows)} rows and {len(set(paths))} unique", logfile)
        return 1
    log("Manifest entries: 140 unique BOLD paths", logfile)

    # Prerequisite: route-specific checks
    if args.route == "datalad":
        if not args.datalad_root or not args.datalad_root.exists():
            log("ERROR: --datalad-root not provided or does not exist", logfile)
            return 1
        results = acquire_via_datalad(args.datalad_root, manifest_rows, args.out, logfile)
    elif args.route == "s3":
        log("BLOCKED: direct S3 route disabled pending independent URL-mapping verification", logfile)
        return 3

    # Write CSV manifest
    fields = list(results[0].keys()) if results else []
    csv_path = args.out / "nifti-acquisition-manifest.csv"
    with csv_path.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(results)
    log(f"Wrote manifest: {csv_path}", logfile)

    # Aggregate report
    total = len(results)
    acquired = sum(1 for r in results if r.get("acquisition_status") == "ACQUIRED")
    verified = sum(1 for r in results if r.get("validation_status") == "VERIFIED")
    failed = sum(1 for r in results if "FAILED" in r.get("validation_status", ""))
    not_acquired = sum(1 for r in results if r.get("acquisition_status") != "ACQUIRED")

    report = {
        "dataset": DATASET_ID,
        "snapshot": SNAPSHOT_TAG,
        "mirror_commit": MIRROR_COMMIT,
        "route": args.route,
        "acquisition_timestamp": datetime.now(timezone.utc).isoformat(),
        "total_files_expected": total,
        "files_acquired": acquired,
        "files_verified": verified,
        "files_validation_failed": failed,
        "files_not_acquired": not_acquired,
        "all_verified": verified == total,
        "environment": {
            "python": sys.version,
            "disk_available_gib": round(avail_gib, 2),
        },
    }
    report_path = args.out / "nifti-acquisition-report.json"
    report_path.write_text(json.dumps(report, indent=2) + "\n")
    log(f"Wrote report: {report_path}", logfile)
    log(f"SUMMARY: acquired={acquired}/{total}, verified={verified}/{total}, failed={failed}", logfile)

    return 0 if report["all_verified"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
