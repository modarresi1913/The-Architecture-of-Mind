# SPM multiband slice-timing correction — 2026-12-20

**Status: code corrected; execution pending. The prior preprocessing attempts must not be treated as valid evidence.**

## Finding

The pinned ds005684 BOLD sidecar for sub-01 reports 45 slices, a repetition time of 1.0 s, and multiband acceleration factor 3. Its 45-element `SliceTiming` vector contains 15 distinct acquisition times, each shared by exactly three slices.

The previous SPM batch supplied the 15-rank acquisition pattern repeated three times as `spm.temporal.st.so`. SPM's slice-timing implementation accepts either (a) a permutation of all slice indices, or (b) one acquisition time in milliseconds per slice. The repeated rank pattern is neither a 45-slice permutation nor a valid time vector. The previous implementation also hard-coded the reference as slice index 1, which is not the appropriate interpretation for a multiband time-vector input.

## Correction

The preprocessing input stage now:

1. Validates all 45 BIDS slice times, 15 unique time groups, exactly three slices per group, multiband factor 3, and TR 1.0 s.
2. Stores the 45 acquisition times in milliseconds in the immutable input manifest for each run.
3. Requires the four runs to carry the same timing vector before SPM uses a shared batch setting.

The SPM stage now supplies the 45 BIDS acquisition times in milliseconds to `spm.temporal.st.so`, and uses the median distinct acquisition time (457.5 ms for the pinned sub-01 sidecar) as the reference time. This uses the documented SPM time-vector mode rather than inventing a slice-index permutation.

## Evidence and validation

- Dataset: OpenNeuro ds005684 v1.0.1, pinned snapshot `87ac231ed1d282d5e1e5d1bd7d210e65ae1152a0`.
- Sidecar: `sub-01/ses-01/func/sub-01_ses-01_task-color_run-01_bold.json`.
- SPM implementation: `spm_slice_timing.m` documents both accepted input modes and switches to time mode when the vector is not a permutation of `1:nslices` and values are within `[0, TR*1000]`.
- SPM source reference: https://github.com/spm/spm12/blob/03ac9473cad402407b6472228377c0167fdc54b8/spm_slice_timing.m
- BIDS source reference: https://github.com/OpenNeuroDatasets/ds005684/blob/87ac231ed1d282d5e1e5d1bd7d210e65ae1152a0/sub-01/ses-01/func/sub-01_ses-01_task-color_run-01_bold.json

Four synthetic tests cover exact millisecond conversion, expected multiband grouping/reference time, and rejection of malformed slice timing metadata. The workflow runs these tests before downloading or preprocessing the dataset.

## Consequence for prior runs

Any SPM preprocessing attempt launched with the old repeated-rank vector is **INVALID / NOT ACCEPTED**, even if it exits successfully or produces images. Do not use its motion parameters, normalized images, or downstream design screen as scientific evidence. Only a fresh run using the corrected code can qualify for review.

This correction validates the slice-timing parameterization only. It does not validate all preprocessing settings, establish neural effects, or support claims about phenomenal consciousness.
