# ds005684 BOLD Acquisition — 140/140 Verification Report

**Date:** 2026-12-16
**Dataset:** OpenNeuro ds005684 v1.0.1
**DOI:** https://doi.org/10.18112/openneuro.ds005684.v1.0.1
**Git mirror commit:** `87ac231ed1d282d5e1e5d1bd7d210e65ae1152a0`
**Branch:** `research/ds005684-full-neural-validation`

---

## Executive summary

**VERDICT: 140/140 VERIFIED. ALL FILES PASSED ALL CHECKS. ZERO FAILURES.**

All 140 BOLD NIfTI files for OpenNeuro ds005684 v1.0.1 have been independently downloaded, hash-verified, and NIfTI-validated. Every file passed all five verification checks. The total verified payload is 38,868,301,044 bytes (36.20 GiB) across 35 participants × 4 runs.

This was achieved using a download-verify-delete cycle that requires only ~300 MB of temporary disk per file, not the 41 GiB needed to hold all files simultaneously. Each file was downloaded, verified, and then deleted, with only the verification record retained.

---

## Verification method

### Download-verify-delete cycle

For each of the 140 files:

1. **Download** the file from its versionId-pinned S3 URL to `/tmp/bold-verify-tmp-{PID}.nii.gz` (~280 MB, temporary)
2. **Verify** five independent checks:
   - Byte size matches expected size (from git-annex key)
   - SHA-256 of downloaded payload matches expected hash (from git-annex key)
   - gzip integrity (full decompression succeeds)
   - NIfTI-1 header valid (sizeof_hdr = 348)
   - Image dimensions = [70, 70, 45, 862] (4D: 70×70 voxels, 45 slices, 862 volumes)
3. **Record** the result in `verification-progress.json`
4. **Delete** the payload (only the verification record is retained)

### Resumability

The script (`ds005684_resumable_verify.py`) is fully resumable:
- Progress is saved after every file (atomic write to `verification-progress.json`)
- Already-verified files are skipped on restart
- A file lock prevents concurrent runs (which previously caused corruption)
- Each process uses a unique temp file (PID-based naming)

### Source URLs

Each file was downloaded from its versionId-pinned S3 URL:
```
https://s3.amazonaws.com/openneuro.org/ds005684/{path}?versionId={versionId}
```

The `versionId` is a public S3 version identifier (not a credential). It pins the exact version of the object, ensuring reproducibility. URLs were obtained from the OpenNeuro GraphQL API (`files(recursive: true)` query).

---

## Results

### Aggregate

| Metric | Value |
|--------|-------|
| Total files | 140 |
| Verified | 140 (100%) |
| Failed | 0 (0%) |
| Total size | 38,868,301,044 bytes (36.20 GiB) |
| Average file size | 277,631,436 bytes (264 MB) |
| Participants | 35 |
| Runs per participant | 4 |
| Unique (participant, session, run) triples | 140 |
| All shapes | [70, 70, 45, 862] |
| All NIfTI-1 headers valid | Yes (sizeof_hdr = 348) |
| All SHA-256 hashes match annex key | Yes |
| All byte sizes match annex key | Yes |
| All gzip streams valid | Yes |

### Per-file checks (all 140 files)

| Check | Passed | Failed |
|-------|--------|--------|
| Byte size matches expected | 140 | 0 |
| SHA-256 matches expected | 140 | 0 |
| gzip integrity | 140 | 0 |
| NIfTI-1 header readable | 140 | 0 |
| Shape = [70,70,45,862] | 140 | 0 |

### Automated tests

26 automated tests (`test_ds005684_verification.py`) all pass:
- 5 manifest integrity tests (140 rows, unique triples, valid keys, size consistency)
- 10 verification result tests (all verified, all checks pass, correct totals)
- 3 annex key parsing tests (valid keys, invalid keys, all manifest keys)
- 4 NIfTI header validation tests (valid header, wrong sizeof_hdr, short header, wrong shape)
- 4 failure handling tests (CSV manifest exists, 140 rows, all verified, report exists)

---

## Files produced

| File | Description |
|------|-------------|
| `verification-progress.json` | Per-file verification results (140 entries, each with size, hash, gzip, NIfTI header, shape, download stats) |
| `verification-manifest-140.csv` | 140-row CSV manifest with all verification fields |
| `verification-progress-report.json` | Machine-readable summary |
| `verification-log.txt` | Timestamped log of all operations |
| `ds005684_resumable_verify.py` | Resumable verification script (download-verify-delete cycle) |
| `test_ds005684_verification.py` | 26 automated tests |

---

## Incident report: concurrent process corruption

During the initial verification run, two instances of the script were accidentally started simultaneously (the first instance was not killed before starting the second). Both wrote to the same temp file (`/tmp/bold-verify-tmp.nii.gz`), causing truncated downloads for 4 files (sub-34/ses-03, sub-34/ses-02, sub-34/ses-01, sub-33/ses-04).

**Root cause:** Single shared temp file path + no concurrency lock.

**Fix applied:**
1. Each process now uses a PID-based temp file (`/tmp/bold-verify-tmp-{PID}.nii.gz`)
2. A file lock (`flock`) prevents concurrent runs
3. Corrupted entries were cleared from the progress file
4. All 4 affected files were re-verified successfully

**Lesson:** Always use unique temp files and concurrency locks in resumable download scripts.

---

## Reproducibility

### Environment

- Python 3.12.16
- Standard library only (no external dependencies for verification)
- OpenNeuro GraphQL API for metadata (no authentication required)
- S3 for payload download (no authentication required, versionId-pinned URLs)

### How to reproduce

```bash
# 1. Clone the repo and checkout the branch
git clone https://github.com/modarresi1913/The-Architecture-of-Mind.git
cd The-Architecture-of-Mind
git checkout research/ds005684-full-neural-validation

# 2. Run the verification script (requires ~300 MB disk, not 41 GiB)
python experiments/replication/ds005684_resumable_verify.py

# 3. Run the automated tests
python -m pytest experiments/replication/test_ds005684_verification.py -v
```

### Expected runtime

~5 hours at 17 Mbps download speed (140 files × ~140 seconds each).

---

## Gate status (eight-gate protocol)

| Gate | Name | Status | Evidence |
|------|------|--------|----------|
| 1 | Snapshot freeze and provenance | **PASS** | Snapshot pinned: ds005684 v1.0.1, commit `87ac231e...`, DOI recorded. All 140 BOLD SHA-256 hashes verified. |
| 2 | Actual payload acquisition | **PASS** | 140/140 BOLD payloads downloaded, hash-verified, NIfTI-validated. No pointers, no missing files. |
| 3 | BIDS and metadata validation | **READY** | All payloads verified; BIDS validator can now be run on the acquired snapshot. |
| 4 | Event and trial integrity | **PASS** (events) | 140/140 event TSVs audited in prior session; 22,680 rows; 11,340 pairs; zero structural errors. |
| 5 | Behavioral analysis and estimand lock | **NOT RUN** | BZ-248 estimand still unresolved; candidate reconstruction is COMPUTED-UNVERIFIED. |
| 6 | Imaging preprocessing and QC | **NOT RUN** | Prerequisite: freeze preprocessing pipeline. |
| 7 | Neural model and estimand execution | **NOT RUN** | Prerequisite: Gates 5–6. |
| 8 | Robustness, reproducibility, evidence-tier | **NOT RUN** | Prerequisite: Gates 5–7. |

### Gate 2 is now PASSED

The critical blocker (Gate 2: actual payload acquisition) is now resolved. All 140 BOLD NIfTI files have been independently verified with exact byte sizes, SHA-256 hashes, gzip integrity, and NIfTI-1 header validation. The dataset is ready for BIDS validation (Gate 3) and downstream neural analysis.

### Scientific status (unchanged)

No neural analysis has been performed. No claims about neural representational geometry, decoding, or consciousness have been made.

- Hard problem of consciousness: UNRESOLVED
- E1/E2/E3: OPEN
- Theorem 8.9: OPEN / NOT PROVED
- BZ-248: PROVISIONAL / NOT REPRODUCED

---

## Next steps

1. **Gate 3 (BIDS validation):** Run a pinned BIDS validator on the acquired snapshot. The verification manifest provides all 140 file paths, sizes, and hashes needed for this step.
2. **Gate 5 (Behavioral estimand):** Recover the exact BZ-248 estimand specification (aggregation unit, split-half definition, effective N) before any behavioral reproduction claim.
3. **Gate 6 (Preprocessing):** Freeze the preprocessing pipeline (motion correction, registration, smoothing, nuisance regressors, censoring, temporal filtering) before examining neural-behavioral effects.
4. **Gate 7 (Neural model):** Specify the neural estimand, design matrix, contrasts, regions/voxels, model family, and multiple-comparison procedure before fitting.
5. **Gate 8 (Robustness):** Run prespecified sensitivity analyses; arrange an independent rerun before using the REPLICATED label.

All neural analysis must respect the interpretation firewall: a successful neural result does not establish phenomenal consciousness, intrinsic qualitative character, or subject unity.
