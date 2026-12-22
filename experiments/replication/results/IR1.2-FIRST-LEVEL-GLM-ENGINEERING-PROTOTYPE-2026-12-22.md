# IR1.2 first-level GLM engineering prototype — scope and validation gate

**Status:** ENGINEERING PROTOTYPE ONLY — NOT CONFIRMATORY  
**Created:** 2026-12-22  
**Purpose:** establish a small, testable numerical core before connecting the model to the 31-subject BOLD cohort.

## What is implemented

`ir12_first_level_glm_ols.py` provides:
- finite/rank validation for a supplied design matrix;
- chunk-compatible ordinary least squares for observations × voxels;
- residual variance and residual degrees of freedom;
- one equal-weight target-color contrast: mean Report minus mean No_Report across the nine target colors;
- voxelwise t-statistics for that contrast.

The intended input design is the current IR1.2 event design at microtime bin 8, concatenated with the six actual SPM realignment parameters. The existing event builder contributes 56 columns; six motion columns yield 62 columns. This assumption must be checked against the real subject inputs and current cohort design-screen outputs before any fit.

## What is not implemented

- SPM12's temporal autocorrelation model / ReML estimation;
- a verified SPM-equivalent first-level model;
- slice-specific timing or a justified primary microtime choice beyond the existing bin-8 candidate;
- a validated analysis mask for the 2-mm functional grid;
- derivative persistence, retrieval, or cryptographic verification;
- a frozen inferential family, multiplicity correction, group model, cross-run decoding, or RSA.

Ordinary least squares is not interchangeable with SPM's classical first-level estimation. This prototype must not be used to claim confirmatory p-values or a successful replication.

## Tests

The companion tests cover rank rejection, exact coefficient recovery in a noise-free synthetic design, agreement with independent voxelwise least squares, contrast direction/weights, and rejection of non-finite BOLD values.

## Gate before real-data execution

1. Run these tests in the repository CI.
2. Confirm the event-design column names/order and 62-column design on a completed subject.
3. Add a separately specified temporal-noise model and validate it against SPM12 before treating outputs as confirmatory.
4. Establish durable derivative storage and retrieval checks. GitHub Actions' 90-day artifacts are temporary transport/evidence, not a long-term archive.
5. Freeze the estimand and group-level inference before opening group neural outcomes.
