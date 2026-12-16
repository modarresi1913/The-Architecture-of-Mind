# Existing Payload Audit Report

**Audit timestamp:** 2026-12-16T17:54:14.740633+00:00
**Dataset:** OpenNeuro ds005684 v1.0.1
**Dataset directory:** `/tmp/my-project/ds005684`
**Manifest source:** `/home/z/my-project/the-architecture-of-mind/experiments/replication/results/ds005684-event-audit/verification/verification-manifest-140.csv`
**Audit method:** SHA-256 recomputation of every physically present file vs expected hash from git-annex key manifest

---

## Filesystem

| Metric | Value |
|--------|-------|
| Filesystem total | 67108864.0 GiB |
| Filesystem free | 29652844.02 GiB |
| Audit duration | 573.5s |

## Results

| Metric | Value |
|--------|-------|
| BOLD files expected | 140 |
| BOLD files found (regular files) | 140 |
| BOLD files that are symlinks | 0 |
| **VERIFIED (SHA-256 match)** | **140/140** |
| Mismatched (size or hash) | 0 |
| Missing | 0 |
| Total verified size | 38,868,301,044 bytes |
| All 140 present and hash-verified | **True** |

## Conclusion

**ALL 140 BOLD PAYLOADS VERIFIED. No re-download needed. Proceed to Gate 3.**
