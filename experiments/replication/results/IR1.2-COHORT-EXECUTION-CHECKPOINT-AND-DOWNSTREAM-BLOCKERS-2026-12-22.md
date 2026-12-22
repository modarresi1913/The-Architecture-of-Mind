# IR1.2 — Cohort execution checkpoint and downstream analysis blockers

**Observed:** 2026-12-22 (GitHub Actions live inspection)  
**Workflow run:** [50970505021](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50970505021)  
**Workflow commit:** `77ef49b5afd4ff44a79605cd33724c332f2ee241`  
**Repository branch inspected:** `main`  
**Status:** RUNNING — NO COHORT-WIDE QC RESULT YET

## 1. Live execution state

The run contains 31 subject matrix jobs. At the inspection point:

- 4 jobs were `in_progress`: sub-01, sub-03, sub-04, and sub-05.
- 27 jobs were `queued`.
- No subject job had completed and no subject job failure was visible in the returned job list.
- All four active jobs had completed successfully: job setup, checkout, dependency installation, timing/QC unit tests, retrieval of the pinned OpenNeuro snapshot and subject inputs, volume splitting, and installation/build of SPM12 r7771 with the official Octave compatibility patch.
- All four were still executing **Run source-matched SPM12 preprocessing (outcome-blind)**.
- The full-payload preprocessing QC, event-plus-motion design screen, and evidence upload steps had not yet run for those jobs.

This is execution progress, not a preprocessing pass. No cohort-wide PASS claim is warranted.

## 2. Scope and inferential boundary

The workflow targets the 31 participants previously classified as geometry-eligible for direct within-participant cross-run voxelwise analysis. The four geometry-blocked participants are not silently reclassified as motion exclusions.

The current run performs preprocessing integrity checks and event-plus-motion design feasibility screens only. It does not estimate first-level GLM betas, run decoding, compute RSA, inspect neural outcomes, or establish an independent replication.

## 3. Verified implementation/provenance defect

The active preprocessing call in `.github/workflows/ds005684-ir1-2-cohort-spm12.yml` invokes:

`experiments/replication/spm_preprocess_subject_octave.m`

However, `experiments/replication/qc_spm_preprocess_sub01.py` currently writes the stale metadata value:

`experiments/replication/spm_preprocess_sub01_octave.m`

The latter is not the script invoked by the cohort workflow. This is a QC provenance-label defect; it is not evidence that the SPM preprocessing command failed.

**Action:** correct the metadata field and add a regression assertion after the current cohort run finishes. Do not modify the path-triggered source/QC files during this live run, because doing so may launch another 31-subject matrix run.

## 4. Critical downstream data-retention blocker

The current subject artifact upload includes:

- input manifest;
- preprocessing QC JSON;
- event-plus-motion design summaries and CSVs;
- SPM preprocessing log;
- four realignment motion files.

It deliberately does **not** upload the smoothed `swar*.nii` volumes. The QC process reads all 3,328 smoothed-volume payloads per subject while the job is running, but those payloads are not retained in the repository or the uploaded artifacts.

Therefore, even a successful 31/31 preprocessing-QC run will not, by itself, make the first-level GLM/decoding stage executable from the durable repository evidence. A durable, versioned derivative-storage route must be established before neural outcome analysis. Do not attempt to store large NIfTI payloads in ordinary Git history.

**Required next engineering step:** choose and test a durable derivative store (for example, a DataLad RIA remote or another content-addressed object store), then record dataset identity, subject/run paths, file hashes, storage location, and retrieval verification. The storage design must be tested on one completed subject before scaling to the cohort. The current workflow must not be described as having preserved the smoothed BOLD derivatives.

## 5. Next gates — in order

1. Let run 50970505021 finish; inspect every subject job, aggregate job, artifact, and committed cohort register.
2. Correct the stale preprocessing-script metadata and add a regression test, without changing scientific parameters.
3. Validate the aggregate register and resolve any missing/failed subject evidence.
4. Implement and verify durable derivative storage on one completed subject; confirm exact retrieval and hashes.
5. Freeze the first-level GLM implementation against the already specified event model and actual six motion regressors. Test it on synthetic data and one real subject without opening group-level outcomes.
6. Only after these gates pass, freeze the cross-run decoding/permutation implementation and its estimands, then authorize the prespecified analysis.

No motion cutoff, censoring rule, participant exclusion, GLM setting, mask, or decoding choice may be selected by looking at neural outcomes.

## 6. Current decision

**Decision: continue outcome-blind preprocessing; do not start confirmatory neural analysis yet.**

The next decisive milestone is not another narrative audit. It is (a) a verified cohort preprocessing register and (b) durable access to the actual smoothed BOLD derivatives, followed by a tested first-level GLM implementation.
