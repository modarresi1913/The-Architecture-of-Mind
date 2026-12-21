# IR1.2 — SPM12 r7771 slice-timing interface audit

**Date:** 2026-12-21  
**Scope:** Static source-level verification only. No participant-level preprocessing output or neural outcome was inspected.

## Question audited

Does the sub-01 preprocessing implementation pass the pinned BIDS slice-acquisition times to SPM12 r7771 using the units and reference-time convention expected by that exact SPM implementation?

## Primary-source findings

The audit compared the repository implementation with the pinned SPM12 r7771 source:

- [`spm_slice_timing.m`](https://github.com/spm/spm12/blob/r7771/spm_slice_timing.m)
- [`config/spm_cfg_st.m`](https://github.com/spm/spm12/blob/r7771/config/spm_cfg_st.m)
- [`config/spm_run_st.m`](https://github.com/spm/spm12/blob/r7771/config/spm_run_st.m)

The source explicitly permits a per-slice acquisition-time vector in **milliseconds** instead of a slice-index permutation. In that mode, the reference-slice argument is also a **reference time in milliseconds**. The correction computes the normalized temporal shift from the difference between each slice time and the reference time, divided by (1000\,TR).

The batch configuration documents the same units. The batch runner derives the timing vector from TR and TA; the preprocessing script's current TA value, (TA=TR-TR/nslices), yields a reconstructed TR of exactly 1.0 s under SPM's timing formula:
[
(nslices-1)\frac{TA}{nslices-1}+(TR-TA)=TR.
]

## Repository implementation checked

In `experiments/replication/spm_preprocess_sub01_octave.m`:

- Each of the four runs reads its own 45-value BIDS `SliceTiming` vector from the pinned input manifest.
- Each vector is converted from seconds to milliseconds before it is assigned to SPM's slice-timing batch field.
- Each run's reference time is computed as the median of that run's 15 distinct acquisition times, in milliseconds.
- The script verifies 15 unique times, exactly three slices per acquisition time, and all values within the TR.
- The four runs are passed separately to the slice-timing batch, preserving run-specific timing metadata.

The split/preparation script independently records the same median reference-time convention in the input manifest. The inspected SPM source and repository implementation therefore agree on the relevant units and argument semantics.

## Result and limits

**Static interface audit: no unit/reference-time mismatch detected.**

This finding is deliberately narrow. It does **not** establish that the realigned or slice-time-corrected images are valid, that preprocessing completed, or that the event model is correct. Those require the running outcome-blind pilot, complete image-payload QC, motion QC, and subsequent SPM-native design comparison.

## Execution state observed during this audit

The static source audit remains valid, but the workflow identifiers and execution state below were refreshed on **2026-12-21 05:08 UTC**:

- Current stricter outcome-blind preprocessing pilot [50728553596](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50728553596): job `preprocess-sub01` has completed input acquisition, retained-volume preparation, multiband slice-timing checks, and pinned SPM12 installation. It is still executing the source-matched SPM12 preprocessing step. The complete 832-volume sequence check, full voxel-payload finite-value QC, motion QC, and artifact upload have not yet run.
- Current SPM-native design validation [50731904719](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50731904719): the expanded independent comparator preflight passed 15/15 tests. The job remains at the step waiting for the current preprocessing pilot artifact. No SPM-native design matrices have been generated or compared.
- Repository consistency, Markdown link, and ds005684 acquisition-safety checks for current `main` commit [019f951882fab885ec05573215fce111b03bd2e6](https://github.com/modarresi1913/The-Architecture-of-Mind/commit/019f951882fab885ec05573215fce111b03bd2e6) completed successfully.

Therefore, the static slice-timing interface audit is **PASS within its stated scope only**. The empirical preprocessing/QC gate and SPM-native design-matrix gate remain **NOT PASSED**. No cohort-wide processing or neural-outcome analysis is authorized by this audit.
