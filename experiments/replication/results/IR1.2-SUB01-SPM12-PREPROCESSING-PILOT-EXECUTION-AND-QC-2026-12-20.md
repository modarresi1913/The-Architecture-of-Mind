# IR1.2 — sub-01 SPM12 preprocessing pilot: execution and QC report

**Execution date:** 2026-12-20  
**Workflow run:** [50652352020](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50652352020)  
**Workflow commit:** `aa5180c7025b306d6e18ffdf8959ae806d0a7340`  
**Artifact:** `ds005684-sub01-spm12-octave-preprocessing-pilot`  
**Artifact SHA-256:** `14a83b50c2f0439682f0e26c0a2d58d649205ec1a88a6b97708150937842a51d`  
**Source dataset:** OpenNeuro `ds005684`, DOI `10.18112/openneuro.ds005684.v1.0.1`, pinned commit `87ac231ed1d282d5e1e5d1bd7d210e65ae1152a0`.

## Execution result

**Execution status: SUCCESS**

The GitHub Actions job completed successfully. All stages passed:

1. Python regression tests for multiband slice timing and preprocessing QC.
2. Retrieval of the pinned OpenNeuro dataset snapshot and sub-01 source files.
3. Removal of volumes 1–30 once per run; retention of volumes 31–862 (832 volumes per run).
4. SPM12 r7771 installation with the official GNU Octave patch.
5. Realignment, slice-timing correction, EPI-to-T1 coregistration, T1 segmentation, normalization, anatomical-mask generation, EPI normalization, and 4-mm smoothing.
6. Independent output-header/motion QC.
7. Outcome-blind event-design plus actual SPM motion-regressor screening.

The four runs yielded 3,328 smoothed output volumes. All 3,328 NIfTI headers were opened and checked. Each image had shape 79 × 95 × 79, 2-mm isotropic voxel size, and identical within-run affine geometry; the cross-run normalized grid check also passed.

## Motion QC

Power framewise displacement (FD) was computed as the sum of absolute translation changes plus 50 mm multiplied by the sum of absolute rotation changes in radians.

| Run | Mean FD (mm) | Median FD (mm) | Maximum FD (mm) | Frames >0.5 mm | Frames >1 mm |
|---:|---:|---:|---:|---:|---:|
| 1 | 0.1981 | 0.1790 | 0.8408 | 16 | 0 |
| 2 | 0.1914 | 0.1650 | 1.1436 | 20 | 1 |
| 3 | 0.1974 | 0.1766 | 2.5422 | 12 | 4 |
| 4 | 0.2111 | 0.1839 | 1.5317 | 23 | 3 |

**Interpretation:** the pipeline produced finite, correctly dimensioned motion estimates. There are motion spikes, particularly in run 3; this must be handled by a predeclared censoring/sensitivity policy before inferential analysis. These counts are descriptive and do not themselves establish an exclusion threshold.

The generated anatomical brain mask was independently checked on its 1-mm grid (157 × 189 × 156; 1,592,465 nonzero voxels). Its grid was not incorrectly compared with the 2-mm EPI grid.

## Event-design plus motion screen

The outcome-blind design screen evaluated eight matrices (four runs × two microtime settings), each with 62 columns (56 task/design columns plus six actual SPM motion regressors).

- Designs evaluated: 8/8
- Rank failures: 0
- Condition number: minimum 147.38; median 163.53; maximum 168.40
- Screen status: `PASS_SCREEN`

**Interpretation:** no rank-deficient design was detected in this limited sub-01 feasibility screen. The condition numbers are not trivial and should be reported, not treated as a guarantee of stable estimates. This screen does not assess BOLD outcomes, GLM betas, decoding performance, or consciousness.

## Scope and limitations

This is a successful **single-participant preprocessing and design-feasibility pilot**, not a completed cohort analysis and not evidence for any consciousness hypothesis.

- The QC opened and checked all 3,328 NIfTI headers, but did **not** exhaustively read every voxel payload or establish image-intensity integrity.
- The design screen covered sub-01 only. It must be repeated for every participant retained in the primary cohort.
- Motion censoring, exclusions, nuisance strategy, ROI/feature definition, cross-validation, permutation scheme, multiple-comparison control, and uncertainty reporting must be frozen before examining neural outcomes.
- The current run did not read BOLD voxel arrays for outcome analysis and produced no decoding or inferential neural result.

## Required next stage

1. Preserve this pilot as the reproducible reference implementation.
2. Define and test a cohort-level orchestration workflow that applies the same pinned source, timing validation, preprocessing, QC, and design screen to each eligible participant without silently relaxing checks.
3. Reconcile participant eligibility with the previously documented geometry audit (31 passing; 4 blocked) and explicitly document any participant-level exceptions.
4. Freeze motion censoring and design-quality rules before outcome inspection.
5. Only after cohort-wide QC passes, begin the preregistered outcome analysis.

## Evidence files

The workflow artifact contains:
- `input-manifest.json` — source and run-specific input/timing manifest.
- `spm-preprocessing.log` — full SPM stage log.
- `preprocessing-qc.json` — image-header, grid, mask, and motion QC.
- `design-with-motion/sub01-design-with-motion-summary.json` — design-screen summary.
- `design-with-motion/sub01-design-with-motion.csv` — per-design diagnostics.
- Motion parameter files for all four runs and the mean EPI reference.

The artifact is retained by GitHub Actions for 90 days. Its checksum is recorded above.
