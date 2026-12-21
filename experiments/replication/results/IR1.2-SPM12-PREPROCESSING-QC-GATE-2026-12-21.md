# IR1.2 — stricter sub-01 preprocessing QC gate

**Date:** 2026-12-21  
**Status:** IMPLEMENTATION HARDENED; NOT YET EXECUTED IN THE ACTIVE PILOT  
**Scope:** Outcome-blind file integrity and spatial-grid validation; no neural outcome analysis.

## Additional spatial-grid invariant

A review of the QC implementation found that checking only voxel dimensions, nonsingular affines, and agreement across runs was insufficient. Four runs could share the same incorrectly translated or flipped grid and still pass. The QC now checks every smoothed image against the exact SPM canonical MNI grid implied by the preprocessing script's declared bounding box and voxel size.

Pinned source: [SPM12 r7771 `spm_get_matdim.m`](https://github.com/spm/spm12/blob/r7771/spm_get_matdim.m). This function documents that when a bounding box and voxel size are specified, SPM uses canonical transverse orientation with the first voxel axis forced negative. Applying that source implementation to:

- EPI: `bb=[-78 -112 -70; 78 76 85]`, `vox=[2 2 2]`
- Anatomical mask: same bounding box, `vox=[1 1 1]`

gives the following expected output geometry:

| Output | Dimensions | Voxel sizes | Expected voxel-to-world affine |
|---|---:|---:|---|
| Normalized/smoothed EPI | 79 × 95 × 79 | 2 mm isotropic | `[-2 0 0 80; 0 2 0 -114; 0 0 2 -72; 0 0 0 1]` |
| Normalized anatomical mask | 157 × 189 × 156 | 1 mm isotropic | `[-1 0 0 79; 0 1 0 -113; 0 0 1 -71; 0 0 0 1]` |

The exact EPI affine is checked on **all 3,328 smoothed-volume headers**; the mask shape and affine are checked independently on its 1-mm grid. Cross-run affine equality remains as a separate check. This prevents a common but wrongly located grid, an x-axis flip, or a translated grid from passing merely because all runs agree with one another.

## Regression coverage added

- Expected SPM MNI affine is used by the valid synthetic-image fixture.
- A shifted but otherwise nonsingular and internally consistent image affine is rejected.
- Wrong voxel size and wrong image shape remain separately tested.
- Full voxel-payload finite-value checks and exact retained filename sequence checks remain in place.

## Execution boundary

The active preprocessing run [50728553596](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50728553596) checked out its code before this affine hardening was committed. Its result, if it completes, cannot be cited as having executed this new affine gate. A fresh pilot execution against the updated `main` code is required before the stricter QC can be declared passed. Do not start a duplicate run while the current one is active; after it terminates, run the updated pilot and require all QC checks to pass.

This is a software/QC implementation improvement only. It is not evidence that the current images pass, that the preprocessing is scientifically optimal, or that any consciousness hypothesis is supported.


## CI preflight failure and correction — 2026-12-21

The first two runs that exercised the new affine invariant (runs [50734248828](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50734248828) and [50734253083](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50734253083)) both stopped at the unit-test stage, before dataset retrieval or SPM processing. The failure was in one synthetic non-finite-payload test fixture: it still used an identity-oriented affine, so the new spatial-grid check correctly rejected the fixture before the test could reach its intended NaN assertion. The validator's affine rejection was expected behavior; the fixture was stale.

Correction committed on `main`:
- `007af21a55227269270a11e2dd71b35c10783415`: the non-finite-payload fixture now uses the declared SPM affine, allowing the test to reach and test the voxel-payload NaN condition.

The corrected test has not yet been observed passing in a fresh Actions run. Therefore the exact-affine QC implementation is **not yet CI-verified**, and no run that failed at the test stage provides preprocessing evidence. The earlier active pilot [50728553596](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50728553596) checked out the pre-affine-QC implementation and cannot satisfy this new gate.
