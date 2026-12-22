# IR1.2 engineering progress — OLS prototype, CI, Dropbox destination, and live-run update

**Observed:** 2026-12-22  
**Branch:** `main`  
**Cohort run:** [50970505021](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50970505021)

## Live cohort status

The latest available job query still returns 30 entries:

- 4 in progress: sub-01, sub-03, sub-04, sub-05.
- 26 queued.
- 0 completed in the returned page.
- 0 artifacts currently listed for the run.

The matrix definition contains 31 subjects, while the job-list response exposes only 30 entries. The status of the unreturned matrix entry is not inferred. No cohort-wide completion or pass is claimed. For the four active jobs, setup, dependency installation, timing/QC unit tests, exact OpenNeuro snapshot retrieval, BOLD splitting, and pinned SPM12 installation have succeeded; source-matched SPM12 preprocessing remains in progress.

## First-level numerical prototype and CI

The numerical core and six synthetic tests remain in:

- `experiments/replication/ir12_first_level_glm_ols.py`
- `experiments/replication/test_ir12_first_level_glm_ols.py`

Dedicated CI workflow:

- `.github/workflows/ir12-glm-prototype-tests.yml`
- Commit: `72d79454a1d4005bbb838b23d8db8c0f14cf4b94`
- Run: [50972062542](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50972062542)

**GitHub Actions result: SUCCESS.** The job completed all steps, including `Run OLS prototype tests`. The workflow has a single job, `numerical-tests`, with conclusion `success`.

The prototype implements finite/rank validation, chunk-compatible OLS, residual variance/df, and an equal-weight target-color Report-minus-No_Report contrast. It remains OLS-only: no temporal autocorrelation/ReML model, no demonstrated SPM equivalence, and no real BOLD fit. It must not be used for confirmatory p-values or described as a completed first-level analysis.

## Dropbox destination created

The user explicitly authorized creation of `/IR1.2-ds005684`. Dropbox confirmed successful creation:

- Path: `/IR1.2-ds005684`
- Folder ID: `id:ZG9U4O0ekugAAAAAAAAACA`
- Current contents: empty.

No dataset files have been uploaded. Creating the folder does not grant GitHub Actions access to Dropbox. The connector's authenticated account is available in ChatGPT, but GitHub Actions still needs a separate secure OAuth/app credential route. Do not request or store credentials in plaintext in chat. The next storage step is to establish a least-privilege Dropbox app/token flow through GitHub Actions secrets, then upload one subject's derivative and verify manifest, SHA-256, retrieval, and byte-for-byte integrity before scaling.

## Durable data and analysis boundary

The active cohort workflow uploads compact QC evidence only; it does not retain smoothed NIfTI payloads. Its GitHub artifacts have 90-day retention, which is not a long-term derivative archive. Durable BOLD derivatives and verified retrieval are still required before full-cohort GLM/decoding.

## Next implementation sequence

1. Allow run 50970505021 to finish; inspect the full matrix result, aggregate job, and actual artifacts.
2. After that run, correct the stale preprocessing-script metadata field and add its regression test without disturbing the live run.
3. Establish least-privilege Dropbox access for GitHub Actions and verify one subject's upload/download hashes.
4. Implement and validate an SPM12-equivalent first-level estimation path (including temporal noise modelling) against synthetic data and one real subject before cohort-wide use.

No neural outcome has been inspected, and no confirmatory neural analysis has been run.
