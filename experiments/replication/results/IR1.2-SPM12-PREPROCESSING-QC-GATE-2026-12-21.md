# IR1.2 — stricter sub-01 preprocessing QC gate

**Date:** 2026-12-21  
**Status:** STRICT SUB-01 PREPROCESSING AND FULL-SERIES QC PASS (RUN 50772365086)  
**Scope:** Outcome-blind file integrity and spatial-grid validation; no neural outcome analysis.

## What the SPM source actually implies

The initial affine constants in this gate were wrong by one voxel along each axis. The first strict end-to-end execution exposed the error: SPM12 preprocessing completed for all four sub-01 runs, but QC rejected the first normalized/smoothed EPI volume because the expected affine was displaced by 2 mm in x, y, and z.

The source-level derivation has now been recalculated directly from the pinned SPM12 r7771 implementation in `spm_get_matdim.m`:

- EPI: `bb=[-78 -112 -70; 78 76 85]`, `vox=[2 2 2]`
- Anatomical mask: same bounding box, `vox=[1 1 1]`
- SPM computes `mn = vx .* min(bb ./ repmat(vx,2,1))`, and `mx = vx .* round(max(bb ./ repmat(vx,2,1)) )`; its matrix maps voxel coordinate [1 1 1] to `mn`.

The corrected expected geometry is:

| Output | Dimensions | Voxel sizes | Correct expected voxel-to-world affine |
|---|---:|---:|---|
| Normalized/smoothed EPI | 79 × 95 × 79 | 2 mm isotropic | `[-2 0 0 78; 0 2 0 -112; 0 0 2 -70; 0 0 0 1]` |
| Normalized anatomical mask | 157 × 189 × 156 | 1 mm isotropic | `[-1 0 0 78; 0 1 0 -112; 0 0 1 -70; 0 0 0 1]` |

Source: [SPM12 r7771 spm_get_matdim.m](https://github.com/spm/spm12/blob/r7771/spm_get_matdim.m). The source documents canonical transverse orientation and a negative first voxel axis when a bounding box and voxel dimensions are supplied.

## Empirical execution and failure

Strict pilot run [50734398750](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50734398750) checked out the corrected test fixture and passed:
- multiband slice-timing reconstruction tests;
- pinned OpenNeuro snapshot retrieval and sub-01 input preparation;
- SPM12 r7771 installation and compatibility setup;
- SPM preprocessing for all four runs (realignment, slice timing, coregistration, segmentation, normalization, smoothing).

The QC step then failed at the first smoothed EPI image, `work/EPIs/1/swar0031.nii`. The observed affine was:

```
[-2 0 0 78
  0 2 0 -112
  0 0 2 -70
  0 0 0 1]
```

The previous expected affine had translation [80, -114, -72]. This is a QC-specification error, not evidence that the SPM output grid is invalid. However, the run is **FAILED**, and none of its preprocessing/QC output is promoted to a PASS. The exact sequence, all 3,328 voxel payloads, and motion QC have not yet completed validation because the affine check stopped at the first image.

## Corrections now required on main

1. Correct EPI and mask affine constants to the exact source-derived values above.
2. Keep the independent checks for image shape, voxel dimensions, full payload finiteness, exact 832-file sequence, motion matrices, and cross-run grid equality.
3. Correct the design workflow's push-trigger fallback pilot ID. Previously, a workflow-dispatch default had been changed, but the push-trigger expression still fell back to the older run ID. The fallback is now set to the strict pilot ID.
4. Initialize Git author identity before DataLad installation in the design workflow. The failed design run showed that git-annex initialization could not create its metadata commit because author identity was unset.

The corrected constants and workflow changes were committed to main as b51842979a79ededef6c6968426e31f9fb46882b. The fresh strict pilot is [50772365086](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50772365086). At the latest check (2026-12-21 09:42 UTC), SPM preprocessing was still in progress; QC had not started and no artifact was available. The affine correction therefore remains unverified by execution. The first design workflow launched from that commit still used the previous fallback pilot ID and therefore refused to proceed after finding that older run had failed. The fallback is now updated to 50772365086; a new design workflow execution is required.

## Scientific boundary

This gate checks data integrity and reproducibility of preprocessing, not whether the preprocessing is scientifically optimal. It does not test a consciousness hypothesis. No GLM, decoding, RSA, participant-level neural outcome analysis, or independent replication has been completed by this run.


## Strict rerun result — 2026-12-21

The corrected strict pilot [50772365086](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50772365086) completed with job conclusion `success`. The source-matched SPM12 r7771 preprocessing stage completed, followed by the full QC step. The QC step checked all 3,328 smoothed-volume files (832 per run), including exact filenames `swar0031.nii` through `swar0862.nii`, every image header, and the complete voxel payload of every image for finite values. All runs shared the expected normalized EPI grid; the corrected SPM affine was observed exactly. All four motion files were finite 832 × 6 matrices. The normalized anatomical mask was also validated on the expected 1-mm SPM grid.

The run's outcome-blind event-design-plus-motion screen evaluated eight designs (four runs × T0=1/8): `PASS_SCREEN`, zero rank failures, zero errors, and condition numbers from 147.38 to 168.40 (median 163.53). This screen concerns event-design and actual SPM realignment confounds only; it did not read BOLD voxel arrays, fit GLMs, or analyze neural outcomes.

The outcome-blind preprocessing artifact is available at [artifact 17428906173](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50772365086/artifacts/17428906173). The QC result is now an executed pass for **sub-01 only**. It does not establish cohort-wide preprocessing readiness or scientific validity of the preprocessing choices. No participant-level neural outcome analysis, decoding, RSA, or consciousness inference was performed.


### Motion diagnostics — interpretation limitation

Power framewise displacement (FD; 50-mm rotation radius) was computed across 831 frame-to-frame transitions per run. These values are descriptive QC outputs; this preprocessing gate did not apply a censoring or participant-exclusion threshold.

| Run | Mean FD (mm) | Median FD (mm) | Maximum FD (mm) | Frames >0.5 mm | Frames >1.0 mm |
|---:|---:|---:|---:|---:|---:|
| 1 | 0.198 | 0.179 | 0.841 | 16 | 0 |
| 2 | 0.191 | 0.165 | 1.144 | 20 | 1 |
| 3 | 0.197 | 0.177 | 2.542 | 12 | 4 |
| 4 | 0.211 | 0.184 | 1.532 | 23 | 3 |

Run 3 contains the largest observed displacement (2.542 mm); run 4 also has a maximum above 1 mm. This does not invalidate the file-integrity QC pass, but it does mean the later first-level analysis must define and apply a justified, outcome-blind motion censoring/sensitivity policy before neural results are interpreted. The six motion regressors alone should not be assumed to neutralize high-motion outlier volumes.


### Artifact retention boundary

The successful workflow artifact preserves the QC JSON, input manifest, preprocessing log, anatomical mask, mean EPI, four motion matrices, and event-design-with-motion outputs. It does **not** archive all 3,328 processed BOLD volumes. The complete voxel payloads were read and checked inside the successful hosted job before artifact upload; an independent party wishing to inspect the full processed image series must rerun the pinned workflow from the immutable inputs. Therefore the recorded result is an executed in-job QC pass with preserved summaries/provenance, not an independently re-read archive of every processed volume.
