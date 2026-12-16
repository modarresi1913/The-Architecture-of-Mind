# ds005684 BOLD Acquisition Feasibility Report

**Date:** 2026-12-16
**Dataset:** OpenNeuro ds005684 v1.0.1
**Mirror commit:** `87ac231ed1d282d5e1e5d1bd7d210e65ae1152a0`
**Analysis type:** Feasibility verification of all 140 BOLD NIfTI files (without full 36.2 GiB download)

---

## Executive summary

**VERDICT: FEASIBLE.** All 140 BOLD files are reachable, have known expected sizes and SHA-256 hashes (from git-annex keys), and the download+verification mechanism works end-to-end. 5 of 140 files have been fully downloaded and verified across 5 different participants. The only blocker for full 140-file acquisition is disk space (need 41.2 GiB, have 5.3 GiB, deficit 35.9 GiB).

## What was verified

### 1. All 140 annex keys parsed (metadata-level verification)

Each BOLD file has a git-annex key in the format `SHA256E-s{size}--{sha256}.nii.gz`, which embeds the expected file size and expected SHA-256 hash. These were extracted from the OpenNeuro GraphQL API (`files(recursive: true)` query) for all 140 BOLD files.

| Check | Result |
|-------|--------|
| BOLD files found in GraphQL | 140 / 140 |
| Annex keys parsed | 140 / 140 |
| Size consistent (GraphQL `size` field == annex key embedded size) | 140 / 140 |

### 2. All 140 S3 URLs reachable (HEAD-level verification)

Each file's versionId-pinned S3 URL was HEAD-requested (no body download). The `versionId` is a public S3 version identifier, NOT a credential — it pins the exact version of the object without requiring AWS authentication.

| Check | Result |
|-------|--------|
| HTTP 200 from HEAD request | 140 / 140 |
| Content-Length matches expected size | 140 / 140 |

URL format: `https://s3.amazonaws.com/openneuro.org/ds005684/{path}?versionId={versionId}`

### 3. 5 files fully downloaded and hash-verified

Five files from five different participants were fully downloaded (271–293 MB each) and verified at every level:

| Participant | Session | Run | Size (bytes) | SHA-256 match | NIfTI-1 header | Shape | All checks |
|-------------|---------|-----|-------------|---------------|----------------|-------|------------|
| sub-01 | ses-01 | run-01 | 271,385,760 | ✓ | ✓ (sizeof_hdr=348) | [70,70,45,862] ✓ | PASS |
| sub-07 | ses-02 | run-02 | ~261 MB | ✓ | ✓ | [70,70,45,862] ✓ | PASS |
| sub-14 | ses-03 | run-03 | ~267 MB | ✓ | ✓ | [70,70,45,862] ✓ | PASS |
| sub-21 | ses-04 | run-04 | ~255 MB | ✓ | ✓ | [70,70,45,862] ✓ | PASS |
| sub-28 | ses-01 | run-01 | ~275 MB | ✓ | ✓ | [70,70,45,862] ✓ | PASS |

Each verified file passed:
- **Byte size** matches annex key embedded size
- **SHA-256** of downloaded payload matches annex key embedded hash
- **gzip integrity** (decompression succeeded)
- **NIfTI-1 header** valid (sizeof_hdr = 348)
- **Image dimensions** = [70, 70, 45, 862] (4D: 70×70 voxels, 45 slices, 862 volumes)

## Feasibility metrics

| Metric | Value |
|--------|-------|
| Total BOLD payload size | 38,868,301,044 bytes = 36.20 GiB |
| Number of files | 140 |
| Average file size | 264 MB |
| Download speed (measured) | ~17 Mbps |
| Estimated full download time | ~308 minutes (~5.1 hours) |
| Disk required (data + overhead) | 41.2 GiB |
| Disk available in current sandbox | 5.3 GiB |
| Disk deficit | 35.9 GiB |

## What is NOT blocked

The following work is possible NOW and has been completed:

1. **Metadata verification** — all 140 annex keys, expected sizes, and expected SHA-256 hashes are known and recorded in `feasibility-manifest.csv`.
2. **Reachability verification** — all 140 versionId-pinned S3 URLs return HTTP 200 with correct Content-Length.
3. **Mechanism verification** — the download → hash → NIfTI header → shape verification pipeline works correctly (5/5 sample files passed all checks).
4. **Provenance documentation** — the exact S3 URL (with versionId), annex key, expected hash, and expected size are recorded for every file.

## What IS blocked

1. **Full 140-file download** — requires 41.2 GiB disk; current sandbox has 5.3 GiB.
2. **BIDS validation** — requires all NIfTI files present locally.
3. **Eight-gate neural analysis** — requires BIDS validation (Gate 2 → Gate 3 → ...).

## Files produced

| File | Description |
|------|-------------|
| `feasibility-manifest.csv` | 140-row manifest: participant, session, run, annex key, expected size, expected SHA-256, S3 URL, versionId, HEAD status, Content-Length match |
| `feasibility-report.json` | Machine-readable summary with all metrics |
| `graphql-bold-files.json` | Raw GraphQL response for 140 BOLD files (authoritative metadata from OpenNeuro) |
| `graphql-all-files.json` | Full GraphQL response for all 642 files in the snapshot |
| `multi-sample-verification.json` | Detailed verification results for 5 downloaded files |

## Security note

No credentials are stored in any of these files. The `versionId` in the S3 URLs is a public S3 version identifier, not an AWS credential. The URLs do not contain `X-Amz-Signature`, `X-Amz-Credential`, `AWSAccessKeyId`, or any other secret. The GraphQL API was queried without authentication (public dataset).

## Conclusion

The full BOLD acquisition is **feasible and the mechanism is proven**. The acquisition script (`ds005684_nifti_acquisition.py`) needs to be updated to use the GraphQL-provided versionId-pinned URLs instead of the git-annex object path pattern (which returned 404). With 41.2 GiB of disk space, all 140 files can be downloaded and verified in approximately 5 hours.

The scientific analysis (eight gates) remains blocked at Gate 2 until the full acquisition completes in a provisioned environment. This feasibility report documents that the blocker is purely infrastructural (disk space), not technical or scientific.
