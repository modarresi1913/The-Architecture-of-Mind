# IR1.2 engineering progress — OLS prototype and live-run update

**Observed:** 2026-12-22 04:25 UTC  
**Branch:** `main`  
**Cohort run:** [50970505021](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50970505021)

## Live cohort status

A fresh GitHub Actions job query returned the first page of 30 jobs:

- 4 in progress: sub-01, sub-03, sub-04, sub-05.
- 26 queued.
- 0 completed in the returned page.
- 0 artifacts currently listed for the run.

The matrix is configured for 31 subjects. The job-list tool returned only 30 entries on this page, so the status of the remaining matrix entry is not inferred. No cohort-wide completion or pass is claimed. Attempts to retrieve active job logs returned a GitHub storage 404 at this observation time; no log content was available to diagnose.

## New first-level numerical prototype

Three files were added to `main` without changing the live workflow's path-triggered source files:

- `experiments/replication/ir12_first_level_glm_ols.py`
- `experiments/replication/test_ir12_first_level_glm_ols.py`
- `experiments/replication/results/IR1.2-FIRST-LEVEL-GLM-ENGINEERING-PROTOTYPE-2026-12-22.md`

The core implements finite/rank validation, chunk-compatible OLS, residual variance/df, and an equal-weight target-color Report-minus-No_Report contrast. Six synthetic checks were executed in an isolated Python validation harness and passed: rank-deficiency rejection, exact coefficient recovery, agreement with voxelwise least squares, contrast weights/direction, positive contrast t-statistic, and non-finite BOLD rejection.

**Important boundary:** these six checks were not run by GitHub Actions, and this is not yet a real-data GLM. The prototype explicitly lacks SPM12's temporal autocorrelation/ReML model and has not been shown equivalent to SPM. It must not produce confirmatory p-values or be described as a completed first-level analysis.

## Storage decision remains open

The active workflow currently uploads compact QC evidence only; it does not retain smoothed NIfTI payloads. Its artifacts are configured for 90-day retention, which is not a long-term derivative archive. A durable object store and verified retrieval path are still required before full-cohort GLM/decoding.

Dropbox was identified as a possible external storage integration, but it is not connected/authorized in this workflow. No storage credentials or bucket have been assumed or fabricated. The user must connect the storage service and authorize a secure upload route, or provide an existing institutional object-store endpoint/credentials through GitHub Actions secrets.

## Next implementation sequence

1. Allow run 50970505021 to finish and inspect the complete matrix result and aggregate evidence.
2. After that run, correct the stale preprocessing-script metadata field and add its regression test.
3. Add CI execution for the new numerical prototype tests.
4. Establish and verify durable storage on one completed subject, including manifest, SHA-256, retrieval, and byte-for-byte verification.
5. Replace the OLS-only prototype with a validated temporal-noise model (or an SPM12 first-level estimation path), then test against synthetic and one real subject before cohort-wide use.

No neural outcome has been inspected, and no confirmatory neural analysis has been run.
