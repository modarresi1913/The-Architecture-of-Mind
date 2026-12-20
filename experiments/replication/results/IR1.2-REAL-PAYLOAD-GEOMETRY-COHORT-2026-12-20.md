# IR1.2 Real-Payload Geometry Cohort Audit — 2026-12-20

**Status:** PASS FOR PRIMARY COHORT n=31; FOUR PARTICIPANTS BLOCKED FOR DIRECT VOXELWISE CROSS-RUN ANALYSIS  
**Dataset:** OpenNeuro ds005684 v1.0.1  
**Pinned source commit:** `87ac231ed1d282d5e1e5d1bd7d210e65ae1152a0`  
**Workflow:** [GitHub Actions run 50628726010](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50628726010)  
**Outcome-blind:** Yes. NIfTI headers and complete-file hashes were inspected; voxel arrays and neural outcomes were not loaded.

## 1. Dataset acquisition and inventory

The hosted workflow independently retrieved the four BOLD payloads for each of 35 participants from the pinned OpenNeuro snapshot and ran the header audit on the real files.

- 35/35 participants audited.
- 140/140 BOLD NIfTI payloads retrieved and hashed.
- 140/140 expected session/run pairs present: ses-01/run-01 through ses-04/run-04 for every participant.
- 140/140 headers readable and 4-D.
- Dataset DOI verified as `doi:10.18112/openneuro.ds005684.v1.0.1`.
- BIDSVersion verified as `1.9.0`.
- Per-run SHA-256, byte count, NIfTI shape, voxel sizes, datatype, affine, orientation, qform/sform codes and matrices, TR, and spatial bounds were recorded in the workflow artifacts.

The workflow artifact is named `ds005684-v1.0.1-full-cohort-geometry-summary` and is attached to run 50628726010. The full derived evidence (cohort summary, 35 participant audits, 140 run-level geometry records, and 140 BOLD SHA-256 entries) is now committed under [ds005684 IR1.2 evidence](ds005684_ir1_2_evidence_2026-12-20/). No raw payload was committed to Git.

## 2. Affine tolerance correction

The first full-payload pass used a tolerance of 0.0001 mm. That threshold was too strict for float32 qform/sform representation and incorrectly flagged two participants despite their within-participant run grids being consistent:

| Participant | Maximum qform/sform absolute delta |
|---|---:|
| sub-12 | 0.000762546 mm |
| sub-35 | 0.000997580 mm |

The audit now uses **0.01 mm** (10 micrometres), which remains 320 times smaller than the 3.2-mm native voxel size. The synthetic suite includes a regression test showing that a 0.0008-mm qform/sform difference is tolerated, while multi-millimetre disagreement remains blocked.

This is not a relaxation that admits the four true geometry failures below: their within-participant affine differences are several millimetres and remain clearly above 0.01 mm.

## 3. Cohort result

**31 primary participants pass.**

| Status | Participants | Interpretation |
|---|---:|---|
| PASS | 31 | Within-participant run grids consistent for direct voxelwise cross-run analysis |
| GEOMETRY BLOCKED | 4 | Exclude from primary direct voxelwise analysis pending validated registration/resampling |
| Critical acquisition/header/inventory failures | 0 | All 35 had complete expected payload and header evidence |

The four geometry-blocked participants are:

| Participant | Within-participant run-grid discrepancy relative to run 1 |
|---|---|
| sub-02 | run-03: 3.7175 mm; run-04: 15.7913 mm |
| sub-06 | run-03 and run-04: 8.8666 mm |
| sub-13 | run-04: 14.7165 mm |
| sub-19 | run-03 and run-04: 10.4089 mm |

The discrepancies are not cross-participant affine differences. They are within-participant run-to-run voxel-to-world mapping differences, which invalidate direct array-index voxelwise comparisons without a validated transform.

## 4. Cohort decision

- **Primary direct voxelwise cohort:** n=31, all four runs per participant.
- **Secondary cohort:** sub-02, sub-06, sub-13, sub-19 remain excluded until a registration/resampling workflow is independently validated on synthetic known transforms and the real data.
- No participant was excluded based on decoding accuracy or any neural outcome.
- Across-participant affine equality is not required for participant-level decoding followed by group inference on scalar metrics.
- The four geometry-blocked participants are not declared unusable for all analyses; only direct cross-run voxelwise comparison is blocked pending validated spatial alignment.

## 5. What this does not establish

This audit is a real-data acquisition and geometry result, not a neural analysis. It does not show that color information is decodable, that neural representational geometry matches subjective similarity, that experience is present or absent, or that the hard problem is solved. The candidate event model still requires actual motion regressors and preprocessing validation before outcome analysis.

**G3 status:** PASS for the declared primary cohort n=31. Secondary inclusion of the four geometry-blocked participants remains blocked.
