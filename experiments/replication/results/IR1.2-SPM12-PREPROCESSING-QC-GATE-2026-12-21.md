# IR1.2 — stricter sub-01 preprocessing QC gate

**Date:** 2026-12-21  
**Status:** CORRECTED AFTER EMPIRICAL EXECUTION; STRICT QC RERUN REQUIRED  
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

The corrected constants and workflow changes are being committed together. A fresh strict pilot and a fresh design-validation workflow are required; neither can be assumed to pass merely because these source-level corrections are now in place.

## Scientific boundary

This gate checks data integrity and reproducibility of preprocessing, not whether the preprocessing is scientifically optimal. It does not test a consciousness hypothesis. No GLM, decoding, RSA, participant-level neural outcome analysis, or independent replication has been completed by this run.
