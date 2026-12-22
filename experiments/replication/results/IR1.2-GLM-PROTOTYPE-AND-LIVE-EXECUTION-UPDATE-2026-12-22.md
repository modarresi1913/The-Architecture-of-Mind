# IR1.2 execution record — cohort QC, motion review, provenance correction, and storage/code retrieval

**Observed:** 2026-12-22  
**Branch:** `main`

## Completed primary-cohort outcome-blind preprocessing/QC

Primary cohort run [50970505021](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50970505021) completed successfully. The committed aggregate reports:

- 31/31 primary geometry-eligible participants with artifacts.
- 31/31 preprocessing QC PASS.
- 31/31 event-plus-motion design screens PASS_SCREEN.
- 3,328 smoothed BOLD volumes checked per subject.
- 8 event designs evaluated per subject; zero rank failures.

Scope is limited to preprocessing integrity and design feasibility. No first-level GLM, decoding, RSA, confirmatory neural analysis, or independent replication is claimed.

## Descriptive motion review

[IR1.2 descriptive motion review](IR1.2-DESCRIPTIVE-MOTION-REVIEW-2026-12-22.md) was added. Across the 31 geometry-eligible participants, the mean of four-run participant mean FD values is 0.2140 mm (sample SD 0.0565; median 0.2056). Highest descriptive values are sub-09 (0.3988 mm), sub-28 (0.3171 mm), and sub-08 (0.3000 mm). These are review flags only, not exclusions. The paper's four motion-exclusion identities and operational rule remain unresolved. The 31-person subset is not fully equivalent to the paper's all-35 summary.

## QC provenance correction and rerun

The QC JSON previously named a non-existent preprocessing script. The QC code now records the actual invoked path, `experiments/replication/spm_preprocess_subject_octave.m`, and a regression test asserts it.

- Source correction commit: `03e7d5d53f4d517e35d4e532cf0082f9724d5cba`
- Regression test commit: `d18e3128804877b9c3ddaf8b379df74dc7d10324`
- The push triggered the existing subject-selectable preprocessing workflow, which defaults to sub-01 on push. Run [51043846941](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/51043846941) is currently in progress. At the latest observation, data retrieval, volume splitting/timing validation, and pinned SPM12 installation had passed; source-matched preprocessing was running. No new QC artifact was available yet.

## OLS prototype CI

The dedicated OLS prototype test workflow [50972062542](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50972062542) completed successfully. The code remains OLS-only, without SPM-equivalent temporal autocorrelation/ReML modelling and without a real-BOLD fit. It is not approved for confirmatory inference.

## Dropbox archive path and verification implementation

Dropbox folders exist:

- `/IR1.2-ds005684`
- `/IR1.2-ds005684/sub-03`

The streaming uploader `experiments/replication/upload_ir12_subject_to_dropbox.py` now:
- creates a subject folder if needed;
- streams tar data through 8-MiB Dropbox upload-session chunks;
- hashes each source file into a manifest;
- uses add mode to avoid overwriting an existing archive;
- downloads the committed archive and verifies byte count and SHA-256 against the upload stream.

Uploader tests passed in GitHub Actions run [51043693269](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/51043693269). These are mocked API tests, not a live Dropbox data transfer.

A manual single-subject archive workflow is present and active:
`.github/workflows/ir12-dropbox-single-subject-pilot.yml`.
It runs only by manual dispatch and requires the repository Actions secret `DROPBOX_ACCESS_TOKEN`. That secret has not been configured by ChatGPT; no token has been requested in plaintext or committed. Therefore no BOLD derivatives have yet been uploaded to Dropbox.

## Original authors' source-code retrieval

The pinned OpenNeuro v1.0.1 Git tree contains two Git-annex symlink entries under `code/fmri_analysis`:
- `job_preprocess_ColSim_verXXXX.m`
- `set_general_info_ColSim.m`

The git-annex branch identifies the public `s3-PUBLIC` remote (bucket `openneuro.org`, prefix `ds005684/`). In the second retrieval attempt, DataLad successfully reported `get(ok)` for both original MATLAB scripts. That run failed only because the workflow incorrectly asserted that materialized annex files must not remain symlinks. The check has been corrected to dereference/copy the files into a normal staging directory before artifact upload.

- Retrieval workflow: `.github/workflows/ir12-retrieve-source-analysis-code.yml`
- Corrected retry: [51044386917](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/51044386917)
- Latest observation: exact snapshot installation completed; retrieval, script printing, and artifact preservation are still pending.

Do not design or claim the authors' GLM until these scripts have been inspected and reconciled with the independent event design. The code retrieval workflow is intended to expose the source files and their SHA-256 hashes for that comparison.

## Immediate next gates

1. Complete and inspect the original source-code retrieval artifact and logs; reconcile the original preprocessing and any analysis configuration with IR1.2.
2. Finish the sub-01 provenance-corrected rerun and verify the QC JSON contains the correct script path.
3. Configure the least-privilege Dropbox app/token in GitHub Actions secrets; then run the manual sub-03 archive pilot and verify the downloaded archive SHA-256. No BOLD transfer is claimed before that succeeds.
4. Freeze motion policy only after the source-paper exclusions are either identified or explicitly declared irreproducible from public methods. No threshold may be tuned against neural outcomes.
5. Implement a validated SPM12 first-level estimation path (including temporal autocorrelation handling) and test against source-derived settings plus synthetic/reference data before real-cohort inference.

**Current scientific boundary:** no neural outcome has been inspected, and no confirmatory neural analysis has been run.
