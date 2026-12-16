#!/usr/bin/env python3
"""Resumable 140-file BOLD verification via download-verify-delete cycle.

This script achieves 140/140 VERIFIED without needing 41 GiB of disk.
For each file:
  1. Download to /tmp/bold-verify-tmp.nii.gz (~280 MB, temporary)
  2. Verify: byte size, SHA-256 vs annex key, gzip integrity, NIfTI-1 header, shape [70,70,45,862]
  3. Record result in verification-progress.json
  4. Delete the payload (keep only the verification record)

Progress is saved after every file. The script is fully resumable: it skips
files already verified (status == VERIFIED) and retries failed files.

Usage:
  python ds005684_resumable_verify.py [--max-files N] [--retry-failed]

Outputs:
  - verification-progress.json: per-file results (140 entries when complete)
  - verification-manifest-140.csv: 140-row CSV manifest
  - verification-log.txt: timestamped log
"""
from __future__ import annotations

import csv
import gzip
import hashlib
import json
import os
import pathlib
import struct
import sys
import time
import urllib.request
import urllib.error
from datetime import datetime, timezone

REPO = pathlib.Path("/home/z/my-project/the-architecture-of-mind")
FEAS_DIR = REPO / "experiments/replication/results/ds005684-event-audit/feasibility"
MANIFEST_CSV = FEAS_DIR / "feasibility-manifest.csv"
GQL_JSON = FEAS_DIR / "graphql-bold-files.json"
OUT_DIR = REPO / "experiments/replication/results/ds005684-event-audit/verification"
OUT_DIR.mkdir(parents=True, exist_ok=True)
PROGRESS_FILE = OUT_DIR / "verification-progress.json"
LOG_FILE = OUT_DIR / "verification-log.txt"
TMP_PAYLOAD = pathlib.Path(f"/tmp/bold-verify-tmp-{os.getpid()}.nii.gz")

EXPECTED_SHAPE = [70, 70, 45, 862]

def now():
    return datetime.now(timezone.utc).isoformat()

def log(msg, also_print=True):
    ts = now()
    line = f"[{ts}] {msg}"
    with open(LOG_FILE, "a") as f:
        f.write(line + "\n")
    if also_print:
        print(line, flush=True)

def load_manifest():
    """Load the 140-file manifest with expected sizes, hashes, and URLs."""
    rows = list(csv.DictReader(open(MANIFEST_CSV)))
    # Also load GraphQL to get the full URLs (manifest has version_id but not full URL)
    gql = json.load(open(GQL_JSON))
    gql_by_key = {f["id"]: f for f in gql}
    entries = []
    for r in rows:
        key = r["annex_key"]
        gql_entry = gql_by_key.get(key, {})
        urls_raw = gql_entry.get("urls", "")
        try:
            urls = json.loads(urls_raw) if isinstance(urls_raw, str) else urls_raw
            url = urls[0] if isinstance(urls, list) and urls else urls
        except (json.JSONDecodeError, TypeError):
            url = ""
        entries.append({
            "participant": r["participant"],
            "session": r["session"],
            "run": r["run"],
            "rel_path": r["rel_path"],
            "annex_key": key,
            "expected_size": int(r["size_from_key"]),
            "expected_sha256": r["sha256_from_key"],
            "s3_url": url,
        })
    return entries

def load_progress():
    """Load existing progress (resumable)."""
    if PROGRESS_FILE.exists():
        return json.load(open(PROGRESS_FILE))
    return {}

def save_progress(progress):
    """Save progress atomically."""
    tmp = PROGRESS_FILE.with_suffix(".tmp")
    tmp.write_text(json.dumps(progress, indent=2))
    tmp.rename(PROGRESS_FILE)

def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def verify_gzip(path):
    try:
        with gzip.open(str(path), "rb") as f:
            while f.read(1024 * 1024):
                pass
        return {"gzip_valid": True}
    except Exception as e:
        return {"gzip_valid": False, "error": str(e)}

def verify_nifti(path):
    try:
        with gzip.open(str(path), "rb") as f:
            header = f.read(348)
        if len(header) < 348:
            return {"nifti_readable": False, "error": "header < 348 bytes"}
        sizeof_hdr = struct.unpack("<i", header[0:4])[0]
        if sizeof_hdr != 348:
            return {"nifti_readable": False, "error": f"sizeof_hdr={sizeof_hdr} (not NIfTI-1)"}
        dims = struct.unpack("<8h", header[40:56])
        ndim = dims[0]
        shape = list(dims[1:1 + ndim])
        pixdim = struct.unpack("<8f", header[76:108])
        return {
            "nifti_readable": True,
            "sizeof_hdr": sizeof_hdr,
            "ndim": ndim,
            "shape": shape,
            "tr_ms": pixdim[4],
            "shape_ok": shape == EXPECTED_SHAPE,
        }
    except Exception as e:
        return {"nifti_readable": False, "error": str(e)}

def verify_file(entry):
    """Download, verify, and delete one BOLD file. Returns result dict."""
    url = entry["s3_url"]
    if not url:
        return {"status": "NO_URL", "error": "no S3 URL in manifest"}

    t0 = time.time()
    try:
        # Download
        urllib.request.urlretrieve(url, str(TMP_PAYLOAD))
        download_s = time.time() - t0
        actual_size = TMP_PAYLOAD.stat().st_size
        actual_sha256 = sha256_file(TMP_PAYLOAD)
        gz = verify_gzip(TMP_PAYLOAD)
        nii = verify_nifti(TMP_PAYLOAD)

        result = {
            "status": "VERIFIED" if (
                actual_size == entry["expected_size"]
                and actual_sha256 == entry["expected_sha256"]
                and gz["gzip_valid"]
                and nii.get("nifti_readable")
                and nii.get("shape_ok")
            ) else "VALIDATION_FAILED",
            "participant": entry["participant"],
            "session": entry["session"],
            "run": entry["run"],
            "rel_path": entry["rel_path"],
            "annex_key": entry["annex_key"],
            "expected_size": entry["expected_size"],
            "actual_size": actual_size,
            "size_ok": actual_size == entry["expected_size"],
            "expected_sha256": entry["expected_sha256"],
            "actual_sha256": actual_sha256,
            "hash_ok": actual_sha256 == entry["expected_sha256"],
            "gzip_valid": gz["gzip_valid"],
            "nifti_readable": nii.get("nifti_readable", False),
            "shape": nii.get("shape", []),
            "shape_ok": nii.get("shape_ok", False),
            "tr_ms": nii.get("tr_ms"),
            "download_time_s": round(download_s, 1),
            "download_mbps": round((actual_size * 8 / download_s) / 1e6, 2) if download_s > 0 else 0,
            "verified_at": now(),
        }
    except urllib.error.HTTPError as e:
        result = {
            "status": "DOWNLOAD_FAILED",
            "participant": entry["participant"],
            "session": entry["session"],
            "run": entry["run"],
            "rel_path": entry["rel_path"],
            "error": f"HTTP {e.code}: {e.reason}",
            "verified_at": now(),
        }
    except Exception as e:
        result = {
            "status": "ERROR",
            "participant": entry["participant"],
            "session": entry["session"],
            "run": entry["run"],
            "rel_path": entry["rel_path"],
            "error": f"{type(e).__name__}: {e}",
            "verified_at": now(),
        }
    finally:
        # ALWAYS delete the payload to save disk
        TMP_PAYLOAD.unlink(missing_ok=True)
    return result

LOCK_FILE = OUT_DIR / ".verification.lock"

def acquire_lock():
    """Prevent concurrent runs that would corrupt temp files."""
    import fcntl
    try:
        lock_fd = os.open(str(LOCK_FILE), os.O_CREAT | os.O_RDWR)
        fcntl.flock(lock_fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        return lock_fd
    except (IOError, OSError):
        print("ERROR: Another verification process is already running. Use 'pkill -f ds005684_resumable_verify' first.", file=sys.stderr)
        sys.exit(2)

def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--max-files", type=int, default=0, help="Max files to process (0 = all)")
    ap.add_argument("--retry-failed", action="store_true", help="Retry files that previously failed")
    ap.add_argument("--start-from", type=int, default=0, help="Start from file index N (0-based)")
    args = ap.parse_args()

    lock_fd = acquire_lock()

    entries = load_manifest()
    progress = load_progress()

    log(f"=== RESUMABLE VERIFICATION START (PID {os.getpid()}) ===")
    log(f"Total files: {len(entries)}")
    log(f"Already in progress file: {len(progress)}")
    verified = sum(1 for v in progress.values() if v.get("status") == "VERIFIED")
    log(f"Already VERIFIED: {verified}")
    log(f"Disk available: {os.statvfs('/tmp').f_bavail * os.statvfs('/tmp').f_frsize / 1024**3:.1f} GiB")

    processed = 0
    for i, entry in enumerate(entries):
        if i < args.start_from:
            continue
        key = entry["annex_key"]

        # Skip already-verified (unless retry-failed and it failed)
        if key in progress:
            existing = progress[key]
            if existing.get("status") == "VERIFIED" and not args.retry_failed:
                continue
            if existing.get("status") != "VERIFIED" and not args.retry_failed:
                # Don't retry failed files unless asked
                continue

        if args.max_files and processed >= args.max_files:
            log(f"Reached --max-files limit ({args.max_files}), stopping.")
            break

        # Check disk space before each download
        avail = os.statvfs('/tmp').f_bavail * os.statvfs('/tmp').f_frsize
        if avail < 500 * 1024 * 1024:  # need at least 500 MB
            log(f"INSUFFICIENT DISK ({avail/1024**3:.1f} GiB), stopping.")
            break

        label = f"sub-{entry['participant']}/ses-{entry['session']}/run-{entry['run']}"
        log(f"[{i+1}/140] Verifying {label}...")
        result = verify_file(entry)
        progress[key] = result
        save_progress(progress)
        processed += 1

        status = result["status"]
        if status == "VERIFIED":
            log(f"  -> VERIFIED (size={result['actual_size']}, hash=OK, nifti=OK, shape={result['shape']}, {result['download_mbps']} Mbps)")
        else:
            log(f"  -> {status}: {result.get('error', 'validation failed')}")

        verified = sum(1 for v in progress.values() if v.get("status") == "VERIFIED")
        log(f"  Progress: {verified}/140 verified, {i+1}/140 processed")

    # Final summary
    verified = sum(1 for v in progress.values() if v.get("status") == "VERIFIED")
    failed = sum(1 for v in progress.values() if v.get("status") != "VERIFIED")
    log(f"=== SUMMARY ===")
    log(f"Verified: {verified}/140")
    log(f"Failed: {failed}")
    log(f"Not yet processed: {140 - len(progress)}")

    # Write CSV manifest
    write_csv_manifest(progress, entries)
    log(f"CSV manifest: {OUT_DIR}/verification-manifest-140.csv")

    return 0 if verified == 140 else 1

def write_csv_manifest(progress, entries):
    """Write the 140-row CSV verification manifest."""
    csv_path = OUT_DIR / "verification-manifest-140.csv"
    fields = [
        "participant", "session", "run", "rel_path", "annex_key",
        "expected_size", "actual_size", "size_ok",
        "expected_sha256", "actual_sha256", "hash_ok",
        "gzip_valid", "nifti_readable", "shape", "shape_ok", "tr_ms",
        "status", "download_time_s", "download_mbps", "verified_at", "error",
    ]
    with open(csv_path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        for entry in entries:
            key = entry["annex_key"]
            r = progress.get(key, {})
            row = {fld: r.get(fld, "") for fld in fields}
            # Fill in expected values from manifest if not in result
            if not row.get("expected_size"):
                row["expected_size"] = entry["expected_size"]
            if not row.get("expected_sha256"):
                row["expected_sha256"] = entry["expected_sha256"]
            if not row.get("annex_key"):
                row["annex_key"] = key
            if not row.get("rel_path"):
                row["rel_path"] = entry["rel_path"]
            if not row.get("participant"):
                row["participant"] = entry["participant"]
            if not row.get("session"):
                row["session"] = entry["session"]
            if not row.get("run"):
                row["run"] = entry["run"]
            if not row.get("status"):
                row["status"] = "NOT_PROCESSED"
            w.writerow(row)

if __name__ == "__main__":
    raise SystemExit(main())
