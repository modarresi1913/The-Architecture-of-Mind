#!/usr/bin/env python3
"""Verify SHA-256 of all 140 physically present BOLD files against expected hashes.

This checks the EXISTING payloads in /tmp/my-project/ds005684/ against the
expected SHA-256 digests embedded in the git-annex keys from the manifest.
No downloading — only hashing what's already on disk.
"""
import csv, hashlib, json, os, pathlib, sys, time
from datetime import datetime, timezone

DATASET_DIR = pathlib.Path("/tmp/my-project/ds005684")
MANIFEST = pathlib.Path("/home/z/my-project/the-architecture-of-mind/experiments/replication/results/ds005684-event-audit/verification/verification-manifest-140.csv")
OUT = pathlib.Path("/home/z/my-project/the-architecture-of-mind/experiments/replication/results/ds005684-event-audit/verification/existing-payload-audit.json")

def now():
    return datetime.now(timezone.utc).isoformat()

def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(4*1024*1024), b""):
            h.update(chunk)
    return h.hexdigest()

# Load expected hashes from my verification manifest
rows = list(csv.DictReader(open(MANIFEST)))
print(f"[{now()}] Manifest entries: {len(rows)}")
print(f"[{now()}] Dataset dir: {DATASET_DIR}")
print(f"[{now()}] Verifying all 140 physically present BOLD files...")
print()

results = []
verified = 0
mismatched = 0
missing = 0
t0 = time.time()

for i, row in enumerate(rows):
    rel = row["rel_path"]
    expected_sha = row["expected_sha256"]
    expected_size = int(row["expected_size"])
    local_path = DATASET_DIR / rel

    entry = {
        "participant": row["participant"],
        "session": row["session"],
        "run": row["run"],
        "rel_path": rel,
        "expected_sha256": expected_sha,
        "expected_size": expected_size,
    }

    if not local_path.exists():
        entry["status"] = "MISSING"
        entry["actual_size"] = None
        entry["actual_sha256"] = None
        missing += 1
    elif local_path.is_symlink():
        entry["status"] = "SYMLINK_NOT_PAYLOAD"
        entry["actual_size"] = local_path.stat().st_size
        mismatched += 1
    else:
        actual_size = local_path.stat().st_size
        entry["actual_size"] = actual_size
        if actual_size != expected_size:
            entry["status"] = "SIZE_MISMATCH"
            entry["actual_sha256"] = None
            mismatched += 1
        else:
            actual_sha = sha256_file(local_path)
            entry["actual_sha256"] = actual_sha
            if actual_sha == expected_sha:
                entry["status"] = "VERIFIED"
                verified += 1
            else:
                entry["status"] = "HASH_MISMATCH"
                mismatched += 1

    results.append(entry)
    if (i+1) % 10 == 0:
        elapsed = time.time() - t0
        print(f"  [{i+1}/140] verified={verified}, mismatched={mismatched}, missing={missing} ({elapsed:.0f}s)")

elapsed = time.time() - t0
print()
print(f"=== EXISTING PAYLOAD AUDIT COMPLETE ({elapsed:.0f}s) ===")
print(f"VERIFIED (SHA-256 matches): {verified}/140")
print(f"MISMATCHED: {mismatched}/140")
print(f"MISSING: {missing}/140")

report = {
    "audit_timestamp": now(),
    "dataset_dir": str(DATASET_DIR),
    "manifest_source": str(MANIFEST),
    "total_files": 140,
    "verified": verified,
    "mismatched": mismatched,
    "missing": missing,
    "all_140_present_and_hash_verified": verified == 140,
    "audit_duration_s": round(elapsed, 1),
    "results": results,
}

OUT.write_text(json.dumps(report, indent=2))
print(f"\nReport: {OUT}")

# Show any mismatches
if mismatched > 0 or missing > 0:
    print("\n=== ISSUES ===")
    for r in results:
        if r["status"] != "VERIFIED":
            print(f"  {r['rel_path']}: {r['status']}")
