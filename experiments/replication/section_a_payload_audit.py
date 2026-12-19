#!/usr/bin/env python3
"""Section A: SHA-256 audit of all 140 physically present BOLD files.

Recomputes SHA-256 for every file in /tmp/my-project/ds005684/ and compares
against the expected hashes from the git-annex key manifest. Does NOT
download anything. Produces JSON, CSV, and MD reports.
"""
import csv, hashlib, json, os, pathlib, sys, time
from datetime import datetime, timezone

DATASET = pathlib.Path("/tmp/my-project/ds005684")
MANIFEST = pathlib.Path("/home/z/my-project/the-architecture-of-mind/experiments/replication/results/ds005684-event-audit/verification/verification-manifest-140.csv")
OUT = pathlib.Path("/home/z/my-project/the-architecture-of-mind/experiments/replication/results/ds005684-event-audit/verification")

def now():
    return datetime.now(timezone.utc).isoformat()

def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(4 * 1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

rows = list(csv.DictReader(open(MANIFEST)))
print(f"[{now()}] Manifest entries: {len(rows)}")
print(f"[{now()}] Dataset: {DATASET}")

# Filesystem info
st = os.statvfs(str(DATASET))
total_fs = st.f_blocks * st.f_frsize
free_fs = st.f_bavail * st.f_frsize

results = []
verified = 0
mismatched = 0
missing = 0
t0 = time.time()

for i, row in enumerate(rows):
    rel = row["rel_path"]
    expected_sha = row["expected_sha256"]
    expected_size = int(row["expected_size"])
    p = DATASET / rel

    rec = {
        "participant": row["participant"],
        "session": row["session"],
        "run": row["run"],
        "rel_path": rel,
        "annex_key": row["annex_key"],
        "expected_size": expected_size,
        "expected_sha256": expected_sha,
    }

    if not p.exists():
        rec.update({"status": "MISSING", "actual_size": None, "actual_sha256": None, "file_type": None})
        missing += 1
    elif p.is_symlink():
        rec.update({"status": "SYMLINK_NOT_PAYLOAD", "actual_size": p.stat().st_size,
                     "actual_sha256": None, "file_type": "symlink"})
        mismatched += 1
    else:
        actual_size = p.stat().st_size
        ftype = "regular_file"
        if actual_size != expected_size:
            rec.update({"status": "SIZE_MISMATCH", "actual_size": actual_size,
                         "actual_sha256": None, "file_type": ftype})
            mismatched += 1
        else:
            actual_sha = sha256_file(p)
            if actual_sha == expected_sha:
                rec.update({"status": "VERIFIED", "actual_size": actual_size,
                             "actual_sha256": actual_sha, "file_type": ftype})
                verified += 1
            else:
                rec.update({"status": "HASH_MISMATCH", "actual_size": actual_size,
                             "actual_sha256": actual_sha, "file_type": ftype})
                mismatched += 1

    results.append(rec)
    if (i + 1) % 20 == 0:
        el = time.time() - t0
        print(f"  [{i+1}/140] verified={verified} mismatched={mismatched} missing={missing} ({el:.0f}s)")

elapsed = time.time() - t0

# Write JSON
report = {
    "audit_timestamp": now(),
    "dataset_dir": str(DATASET),
    "manifest_source": str(MANIFEST),
    "filesystem_total_bytes": total_fs,
    "filesystem_free_bytes": free_fs,
    "filesystem_total_gib": round(total_fs / 1024**3, 2),
    "filesystem_free_gib": round(free_fs / 1024**3, 2),
    "total_files": 140,
    "verified": verified,
    "mismatched": mismatched,
    "missing": missing,
    "all_140_present_and_hash_verified": verified == 140,
    "audit_duration_s": round(elapsed, 1),
    "results": results,
}
json_path = OUT / "existing-payload-audit.json"
json_path.write_text(json.dumps(report, indent=2))

# Write CSV
csv_path = OUT / "existing-payload-audit.csv"
fields = ["participant","session","run","rel_path","annex_key","expected_size","actual_size",
          "expected_sha256","actual_sha256","file_type","status"]
with open(csv_path, "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=fields)
    w.writeheader()
    for r in results:
        w.writerow({k: r.get(k, "") for k in fields})

# Write MD
md = f"""# Existing Payload Audit Report

**Audit timestamp:** {now()}
**Dataset:** OpenNeuro ds005684 v1.0.1
**Dataset directory:** `{DATASET}`
**Manifest source:** `{MANIFEST}`
**Audit method:** SHA-256 recomputation of every physically present file vs expected hash from git-annex key manifest

---

## Filesystem

| Metric | Value |
|--------|-------|
| Filesystem total | {report['filesystem_total_gib']} GiB |
| Filesystem free | {report['filesystem_free_gib']} GiB |
| Audit duration | {report['audit_duration_s']}s |

## Results

| Metric | Value |
|--------|-------|
| BOLD files expected | 140 |
| BOLD files found (regular files) | {sum(1 for r in results if r['file_type']=='regular_file')} |
| BOLD files that are symlinks | {sum(1 for r in results if r['file_type']=='symlink')} |
| **VERIFIED (SHA-256 match)** | **{verified}/140** |
| Mismatched (size or hash) | {mismatched} |
| Missing | {missing} |
| Total verified size | {sum(r['actual_size'] for r in results if r['status']=='VERIFIED'):,} bytes |
| All 140 present and hash-verified | **{verified == 140}** |

## Conclusion

{'**ALL 140 BOLD PAYLOADS VERIFIED. No re-download needed. Proceed to Gate 3.**' if verified==140 else '**ISSUES FOUND — see JSON/CSV for details.**'}
"""
(OUT / "existing-payload-audit.md").write_text(md)

print(f"\n=== AUDIT COMPLETE ({elapsed:.0f}s) ===")
print(f"VERIFIED: {verified}/140")
print(f"MISMATCHED: {mismatched}")
print(f"MISSING: {missing}")
print(f"All 140 verified: {verified == 140}")
print(f"JSON: {json_path}")
print(f"CSV: {csv_path}")
print(f"MD: {OUT}/existing-payload-audit.md")
