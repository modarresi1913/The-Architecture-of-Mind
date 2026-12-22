# IR1.2 engineering progress — completed primary cohort, OLS CI, and Dropbox archive path

**Observed:** 2026-12-22  
**Branch:** `main`  
**Primary-cohort workflow:** [50970505021](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50970505021)

## Primary-cohort preprocessing and outcome-blind QC

The GitHub Actions run completed with conclusion **success**. The aggregate evidence committed to `main` reports:

- 31/31 primary geometry-eligible subjects with artifacts.
- 31/31 preprocessing QC PASS.
- 31/31 event-plus-motion design screens PASS_SCREEN.
- 3,328 smoothed BOLD volumes checked per subject (4 runs × 832 retained volumes).
- 8 event designs evaluated per subject; zero rank failures.
- Aggregate cohort status: `PASS_PREPROCESSING_QC_AND_DESIGN_SCREEN`.

This is a preprocessing-integrity and design-feasibility result only. It is not a first-level GLM, decoding, RSA, confirmatory neural analysis, or independent replication. The workflow explicitly records that source-paper motion exclusions have not yet been reconciled and that a primary/sensitivity motion policy has not yet been frozen. No post-hoc FD exclusion threshold is inferred from these QC outputs.

The matrix job listing endpoint returned 30 entries on its first page, but the committed aggregate register explicitly contains all 31 expected subjects and reports all 31 passing. The run itself has conclusion `success`.

## OLS prototype CI

Dedicated workflow:

- `.github/workflows/ir12-glm-prototype-tests.yml`
- Run: [50972062542](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50972062542)
- Result: success; the OLS numerical test step passed.

The OLS prototype remains an engineering prototype without SPM-equivalent temporal autocorrelation/ReML modelling. It has not been fitted to real BOLD data and is not approved for confirmatory inference.

## Dropbox archive destination and uploader

The user-authorized Dropbox folder exists:

- `/IR1.2-ds005684`
- Subject pilot folder: `/IR1.2-ds005684/sub-03`
- Both were created successfully; the folders currently contain no derivative archive.

A streaming tar uploader was added:

- `experiments/replication/upload_ir12_subject_to_dropbox.py`
- `experiments/replication/test_upload_ir12_subject_to_dropbox.py`
- `.github/workflows/ir12-dropbox-uploader-tests.yml`

The uploader streams an archive in 8-MiB Dropbox upload-session chunks, computes SHA-256 for each included source file, writes a manifest, creates the subject folder if needed, uses Dropbox add mode (no overwrite), and checks the returned archive byte size. Its tests cover chunk offsets, small-file session handling, file hashing, and folder-conflict behavior.

Latest uploader CI run: [51043122517](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/51043122517) — success; all uploader tests passed.

**No BOLD derivative has yet been uploaded to Dropbox.** The current cohort run has already finished and its ephemeral worker directories were removed. The compact GitHub artifacts do not contain the full smoothed NIfTI payloads. Therefore this is an uploader implementation and tested code path, not an end-to-end data transfer.

## Remaining storage authorization gate

The Dropbox connector used in ChatGPT is connected, but this does not provide GitHub Actions with an OAuth token. The uploader requires a least-privilege Dropbox access token supplied as the GitHub Actions secret `DROPBOX_ACCESS_TOKEN`. Do not paste that token into chat or commit it to the repository.

Before rerunning preprocessing for a storage pilot, the user must create/configure a Dropbox app with the required file-content write permission, authorize it, and add its token through GitHub repository Settings → Secrets and variables → Actions. Once the secret exists, a single-subject workflow should be run first, followed by download and SHA-256 verification. Only after that succeeds should the full cohort be reprocessed for durable storage.

## Next scientific steps

1. Reconcile source-paper participant motion exclusions with the observed FD distributions without inventing thresholds.
2. Freeze a versioned primary/sensitivity motion policy before neural outcomes are inspected.
3. Establish and verify the single-subject Dropbox derivative archive end to end.
4. Implement an SPM12-equivalent first-level model, including temporal autocorrelation handling, and validate it against a known SPM reference before any confirmatory cohort analysis.

No neural outcome has been inspected, and no confirmatory neural analysis has been run.
