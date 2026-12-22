# IR1.2 engineering progress — OLS prototype, CI wiring, and live-run update

**Observed:** 2026-12-22 (latest tool observation; exact wall-clock timestamp not exposed)  
**Branch:** `main`  
**Cohort run:** [50970505021](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50970505021)

## Live cohort status

A fresh GitHub Actions job query returned 30 jobs:

- 4 in progress: sub-01, sub-03, sub-04, sub-05.
- 26 queued.
- 0 completed in the returned page.
- 0 artifacts currently listed for the run.

The matrix definition contains 31 subjects, while the available job-list response exposes only 30 entries. The status of the unreturned matrix entry is not inferred. No cohort-wide completion or pass is claimed. Active job steps have completed setup, dependency installation, timing/QC unit tests, exact OpenNeuro snapshot retrieval, BOLD splitting, and pinned SPM12 installation; source-matched SPM12 preprocessing is still in progress for all four active jobs.

## First-level numerical prototype and test coverage

The numerical core and six synthetic tests remain in:

- `experiments/replication/ir12_first_level_glm_ols.py`
- `experiments/replication/test_ir12_first_level_glm_ols.py`

A dedicated CI workflow was added to main:

- `.github/workflows/ir12-glm-prototype-tests.yml`
- Commit: `72d79454a1d4005bbb838b23d8db8c0f14cf4b94`

The workflow is configured for push, pull-request, and manual dispatch events, and its path filters are limited to the OLS core, its test file, and this CI workflow. It does not modify or match the live cohort workflow's path-triggered source files.

The exact current source and test file contents were copied into an isolated validation directory and run with pytest: **6 passed**. This verifies the current code and tests in the local validation environment, but it is not evidence of a successful GitHub Actions run. A commit-scoped workflow-run lookup returned no runs for the CI commit at the time checked; GitHub's Actions workflow metadata reports the new workflow as active. Do not describe CI as green until an actual run is observed.

The prototype implements finite/rank validation, chunk-compatible OLS, residual variance/df, and an equal-weight target-color Report-minus-No_Report contrast. It remains OLS-only: no temporal autocorrelation/ReML model, no demonstrated SPM equivalence, and no real BOLD fit. It must not be used for confirmatory p-values or described as a completed first-level analysis.

## Durable storage blocker

The active cohort workflow uploads compact QC evidence only; it does not retain smoothed NIfTI payloads. Its GitHub artifacts have 90-day retention, which is not a long-term derivative archive. Durable BOLD derivatives and verified retrieval are still required before full-cohort GLM/decoding.

The Dropbox connector is now connected and the account identity has been verified. The visible Dropbox root currently contains only a `Videos` mount; no research destination folder has been selected or created. The connector connection does not itself provide GitHub Actions with Dropbox API credentials. A secure upload path still requires a Dropbox app/OAuth setup and user-provided GitHub Actions secrets (or an existing institutional object-store endpoint). No credentials have been assumed, requested in plaintext, or fabricated, and no BOLD files have been uploaded.

## Next implementation sequence

1. Allow run 50970505021 to finish; inspect the full matrix result, aggregate job, and actual artifacts.
2. After that run, correct the stale preprocessing-script metadata field and add its regression test without disturbing the live run.
3. Observe an actual run of the dedicated OLS CI workflow; until then, report only the six passing local tests.
4. Confirm a durable Dropbox destination and a secure GitHub Actions credential route; test one subject with manifest, SHA-256, retrieval, and byte-for-byte verification before scaling.
5. Implement and validate an SPM12-equivalent first-level estimation path (including temporal noise modelling) against synthetic data and one real subject before cohort-wide use.

No neural outcome has been inspected, and no confirmatory neural analysis has been run.
