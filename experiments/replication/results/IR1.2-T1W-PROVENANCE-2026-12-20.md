# IR1.2 T1w Input Provenance — 2026-12-20

**Status:** PASS — 35/35 session-01 anatomical inputs retrieved and header-audited  
**Dataset:** OpenNeuro ds005684 v1.0.1  
**Pinned source commit:** `87ac231ed1d282d5e1e5d1bd7d210e65ae1152a0`  
**Workflow:** [GitHub Actions run 50630776866](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50630776866)  
**Permanent evidence:** [T1w JSON, CSV and SHA-256 manifest](ds005684_ir1_2_evidence_2026-12-20/t1w/)

## Result

- 35/35 session-01 run-01 T1w payloads retrieved.
- 35/35 file hashes recorded and committed.
- 35/35 NIfTI headers readable; no missing files or header errors.
- All files are 3-D, shape 176 × 240 × 256, with 1.0-mm isotropic voxel sizes.
- Total compressed payload size: approximately 0.320 GiB.
- The audit inspected headers and complete-file hashes only; no T1 voxel arrays were analyzed.

## Input selection policy

The independent IR1.2 preprocessing reconstruction uses the session-01 run-01 T1w image as the single anatomical reference for each participant. This is a consistent, pinned choice and matches the sub-01 preprocessing pilot. It is not claimed to reproduce the original investigators' exact T1 selection, which is not explicitly identified in the deposited preprocessing script.

## Boundary

This closes the T1w provenance component of G1 for the pinned dataset inputs. It does not validate segmentation, coregistration, normalization, or preprocessing. Those remain under G6 and the ongoing SPM12/Octave pilot.
