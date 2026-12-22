# IR1.2 execution record — cohort QC, source-code retrieval, and BIDS timing correction

**Observed:** 2026-12-22  
**Branch:** `main`

## Completed primary-cohort outcome-blind preprocessing/QC — historical run

Primary cohort run [50970505021](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50970505021) completed successfully and its aggregate reported 31/31 preprocessing QC PASS and 31/31 design screens PASS_SCREEN, with 103,136 smoothed volumes checked and zero rank failures.

**Critical qualification added after source-code retrieval:** that run used the median BIDS slice acquisition time as the SPM reference. The deposited source configuration specifies reference slice 1. The run's image-integrity and motion-QC observations remain historical, but those derivatives are superseded for source-intent/BIDS-corrected preprocessing and must not be used for downstream neural analysis.

## Original source-code retrieval and forensic finding

The two MATLAB files in the pinned OpenNeuro v1.0.1 `code/fmri_analysis` directory were retrieved successfully from Git-annex `s3-PUBLIC` and preserved as artifact in [run 51044386917](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/51044386917):

- `job_preprocess_ColSim_verXXXX.m`, SHA-256 `a0b8efeb57619c50ea01ef151acf3bc6470fa03bc2e08b12b8802d985919534c`.
- `set_general_info_ColSim.m`, SHA-256 `79852e1b9cfa2a8c66817a37007b44d55c35393d25f606e548ca9bac2a3d119c`.

The source config defines 40 event conditions (20 per Report/No_Report condition) and six nuisance motion regressors. It references an external `regressors.xlsm` workbook (sheet `reg 20220126`) for contrast names and weights. That workbook and a separate first-level GLM estimation script are absent from the pinned dataset's `code/fmri_analysis` directory. Exact reconstruction of the original contrast matrix is therefore not currently possible from the deposited source files.

### Slice-timing issue discovered

The deposited source's repeated `sliceOrder=[1,9,2,10,...,8]` pattern is a multiband rank vector, not a 1–45 slice-index permutation. The pinned SPM12 r7771 `spm_slice_timing` implementation interprets non-permutation vectors as per-slice times in milliseconds. Therefore, the deposited vector would be interpreted as only 1–15 ms, not the BIDS acquisition times of 0–915 ms.

The BIDS sidecars' timing ranks match the source pattern, and slice 1 is acquired at 0 ms. IR1.2 now preserves the source's intended `referenceSlice=1` using the actual BIDS time of slice 1, while using the true BIDS per-slice timing vector. This is a documented correction, not literal replication of the source's erroneous rank-as-millisecond vector. The previous median-reference implementation is superseded.

## Task-source and BIDS event reconciliation

The two original task scenarios were retrieved, SHA-256 verified, and permanently archived in [commit cff5ba2](https://github.com/modarresi1913/The-Architecture-of-Mind/commit/cff5ba2). Their hashes are recorded in `reference/ds005684-v1.0.1/SOURCE_PROVENANCE.md`.

The task code defines 82 trials/run: one unscored reference-color trial plus 81 scored trials (41 Report, 40 No_Report in CB1). CB1/CB2 counterbalance the circle/square mapping. It records separate evaluation-screen, first cursor movement, final selection, and reminder onsets. BIDS contains only 81 Stim and 81 Eval rows per run; in sub-01/run-01 the Eval-Stim interval median is 7.340678 s, consistent with the post-evaluation reminder after the 4-s decision window and 2-s ISI. The current 56-column independent design correctly treats Eval as reminder and approximates the rating period as a boxcar, but cannot recover the source model's separate selection-onset regressor.

## Motion review

[Descriptive motion review](IR1.2-DESCRIPTIVE-MOTION-REVIEW-2026-12-22.md) remains valid for the 31-participant subset because FD is calculated from realignment parameters before slice-timing correction. Mean participant-level four-run FD is 0.2140 mm (sample SD 0.0565; median 0.2056). sub-09, sub-28, and sub-08 are descriptive high-motion flags, not automatic exclusions. The paper's four motion-exclusion identities/rule remain unresolved.

## Corrective implementation committed

- BIDS reference time is now the acquisition time of slice 1, not the median slice time.
- The manifest records reference slice index 1 and its actual time.
- Octave preprocessing validates and consumes that reference metadata.
- Regression tests assert first-slice reference behavior and run-specific reference timing.
- The subject-selectable preprocessing workflow is manual-dispatch only, preventing a duplicate sub-01 push run. The 31-subject cohort workflow remains the push-triggered validation path.

A fresh 31-subject outcome-blind cohort run [51045060838](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/51045060838) was triggered by the corrected split/timing and SPM preprocessing code. At the latest observation it was still `pending` and the job-list endpoint returned no jobs; no completion is inferred. The earlier sub-01 run [51043846941](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/51043846941) is still running the superseded median-reference implementation and must not be used. The cohort workflow has also been updated to pin future jobs to the immutable triggering commit. The corrected cohort result must be inspected before downstream GLM work.

## Other validation and storage status

- OLS prototype CI [50972062542](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50972062542): success; OLS remains non-confirmatory and lacks SPM-equivalent temporal autocorrelation/ReML.
- Dropbox uploader tests [51043693269](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/51043693269): success, including mocked upload-session and download-hash verification.
- Dropbox folders `/IR1.2-ds005684` and `/IR1.2-ds005684/sub-03` exist, but no BOLD derivatives have been uploaded.
- The manual Dropbox archive workflow requires the GitHub Actions secret `DROPBOX_ACCESS_TOKEN`; it has not been configured. No credentials were requested in plaintext or committed.

## Next gates

1. Inspect the new corrected 31-subject cohort run and verify the per-run reference times in the input manifests.
2. Preserve the source-literal timing vector as a forensic sensitivity variant; do not silently treat it as physical BIDS timing.
3. Reconcile or explicitly declare unavailable the original contrast workbook; do not claim exact reproduction of original first-level contrasts.
4. Implement a validated SPM12 first-level estimation model with temporal autocorrelation handling and clearly separate it from the unavailable original contrast model.
5. Configure the Dropbox secret and complete a single-subject upload/download SHA-256 verification before claiming durable derivative storage.

**No neural outcome has been inspected, and no confirmatory neural analysis has been run.**


## Current execution queue and provenance guard

At the latest live check:

- Legacy cohort run [51043832227](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/51043832227): 4 subject jobs in progress (sub-01/03/04/05), 26 queued. It was triggered before the slice-timing correction. Its actual checkout must be verified from each uploaded `input-manifest.json`; do not accept its derivatives unless the recorded reference times equal each run's BIDS slice-1 timing.
- Corrected cohort run [51045060838](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/51045060838): still pending; no jobs returned yet.
- Two legacy single-subject runs [51043831985](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/51043831985) and [51043846941](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/51043846941) remain in SPM preprocessing. They were started before the BIDS reference-slice correction and are not accepted as corrected evidence.

The subject-selectable and Dropbox pilot workflows are now manual-dispatch only, preventing further push-triggered duplicate subject runs. The cohort workflow's future jobs are pinned to `${{ github.sha }}` for both preprocessing and aggregation checkouts; its push path filter no longer triggers on workflow-only edits. Step labels now correctly say BIDS-timing-corrected rather than source-matched. The existing queued/in-progress runs were created under earlier workflow definitions, so their manifests must be inspected before any output is accepted.


## Corrected slice-timing regression CI

The isolated BIDS reference-slice regression workflow [51047547903](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/51047547903) completed successfully: **6 passed**. It verifies the 45-slice multiband rank pattern, true BIDS per-slice times, first-slice reference time, run-specific timing, and that the Octave preprocessor consumes the manifest reference metadata.

The cohort workflow's split-script push trigger has been restored for future changes. Its own workflow file is excluded from push paths, and both matrix and aggregate checkouts are pinned to the immutable triggering commit for future runs.
