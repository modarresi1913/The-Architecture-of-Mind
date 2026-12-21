# IR1.2 — SPM12 r7771 event-onset origin and discarded-prefix audit

**Date:** 2026-12-21  
**Scope:** Static source/data audit for the four pinned sub-01 runs only. No BOLD voxel values or neural outcomes were inspected.

## Question

After removing original BOLD volumes 1–30, do any modeled events occur before the retained-series time origin? If so, would the independent Python event model's negative-onset handling diverge from SPM12 r7771?

## Exact SPM12 r7771 behavior

The pinned SPM12 r7771 source was inspected directly:

- [spm_get_ons.m at r7771](https://github.com/spm/spm12/blob/r7771/spm_get_ons.m)
- [spm_Volterra.m at r7771](https://github.com/spm/spm12/blob/r7771/spm_Volterra.m)
- [spm_get_bf.m at r7771](https://github.com/spm/spm12/blob/r7771/spm_get_bf.m)
- [spm_hrf.m at r7771](https://github.com/spm/spm12/blob/r7771/spm_hrf.m)

spm_get_ons places the stimulus function on a microtime grid with a 32-bin offset (ton = round(ons*TR/dt)+33) and clamps indices below the first bin (ton = max(ton,1)). spm_Volterra convolves this stimulus function with the SPM basis and truncates to the stimulus-function length; spm_fMRI_design samples the convolved matrix using the same 32-bin offset plus T0. The independent Python implementation uses a retained-series time origin and skips negative relative onsets. These behaviors would need explicit reconciliation if any modeled event preceded the retained-series origin.

## Pinned sub-01 event timing check

The exact BIDS event files were read from OpenNeuro ds005684 snapshot commit 87ac231ed1d282d5e1e5d1bd7d210e65ae1152a0. The first observed Stim and earliest modeled event (the inferred initial reference event, Stim minus 3.0 s) are:

| Run | First BIDS Stim (s) | Earliest modeled event (s, original run origin) | Relative to retained origin at 30 s |
|---:|---:|---:|---:|
| 1 | 35.022616 | 32.022616 | 2.022616 |
| 2 | 35.522540 | 32.522540 | 2.522540 |
| 3 | 35.523517 | 32.523517 | 2.523517 |
| 4 | 35.520060 | 32.520060 | 2.520060 |

The other modeled event families begin later: pre-stimulus cue at Stim−1.0 s, post-colour fixation at Stim+0.3 s, and rating window at Stim+1.3 s. BIDS Stim and Eval events are also later than the initial reference event.

**Minimum modeled onset across the four runs is +2.022616 s relative to the retained-series origin.** Therefore, for this pinned sub-01 input, no modeled event has a negative retained-series onset; the Python branch that skips negative onsets is not activated. The suspected negative-onset mismatch is **not present in these four runs**.

## Decision and limits

- No code change is justified by this specific suspected mismatch.
- The 30-second event-origin correction remains appropriate for the inspected sub-01 files.
- This is not a full-cohort event-origin audit. It does not establish that all 140 participant/run event files have the same boundary property.
- It does not validate the HRF matrix numerically, the SPM-native design matrices, preprocessing outputs, or any neural result.
- The preprocessing pilot [50728553596](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50728553596) remains in progress at the SPM12 preprocessing step at the time of this report; no artifact was available. The design workflow [50731904719](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50731904719) remains waiting for that artifact.

**Conclusion:** The edge case was investigated against the exact SPM12 r7771 implementation and pinned sub-01 event data. It is ruled out for the current four-run pilot, not assumed away for the cohort.
