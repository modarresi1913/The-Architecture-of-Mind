# IR1.2 source-paper motion-exclusion reconciliation — 2026-12-22

## Purpose

Record what the primary ds005684 data-descriptor paper actually states about motion-related exclusions, and prevent the IR1.2 reconstruction from silently equating its geometry-based exclusions with the paper's four fMRI-analysis exclusions.

## Primary source inspected

Hirao, T., Miyamae, M., Matsuyoshi, D., et al. (2025). *A neuroimaging dataset during sequential color qualia similarity judgments with and without reports*. Scientific Data 12, 389. https://doi.org/10.1038/s41597-025-04511-0  
Open full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC11885459/

Relevant source passages:
- Methods / Participants: the paper states that four participants were excluded due to excessive head motion (full text, lines 68–72).
- Technical Validation / Preprocessing: SPM12 preprocessing is described (lines 208–211).
- FD and tSNR: FD was calculated per functional run from the six realignment motion parameters (lines 212–214).
- Statistical analyses: six head-motion parameters were nuisance covariates in the described first-level model (lines 215–218).
- Technical Validation / FD and tSNR: the across-run average FD across all 35 participants is reported as 0.22 (SD 0.06) (lines 351–360).
- Activation for color observation: the paper again says four participants with sudden and large body movements were excluded from fMRI analysis (lines 369–371).

## What is and is not specified

1. The article explicitly reports four motion-related exclusions from fMRI analysis.
2. The accessible article text does **not** identify those four participant IDs.
3. The accessible article text does **not** specify a numerical FD threshold, a run-level exclusion threshold, a volume-censoring rule, or a reproducible operational definition for “sudden and large body movements.”
4. The article reports FD summary information for all 35 participants, including the across-run mean (0.22, SD 0.06). This is not itself an exclusion threshold.
5. The methods describe six realignment parameters as nuisance covariates; this does not establish that the current reconstruction's geometry-blocked participants are the same four participants excluded from the paper's fMRI analyses.

## Consequence for IR1.2

- Keep the four geometry-blocked participants (sub-02, sub-06, sub-13, sub-19) labelled **GEOMETRY_BLOCKED** for the specific direct cross-run voxelwise analysis only.
- Do not relabel them as the paper's four motion-excluded participants.
- Do not infer the paper's exclusion identities from geometry compatibility, mean FD, or any post hoc threshold.
- Do not invent an FD cutoff to force agreement with the paper.
- Preserve all 35 participants' motion summaries where technically available, and report run-wise mean FD plus transparent displacement summaries (including the distribution and counts above descriptive levels) before freezing any IR1.2 motion policy.
- Any proposed operational motion rule must be justified independently, documented before neural-outcome analysis, and accompanied by sensitivity analyses. It must not be tuned against neural results.
- If the original authors' exact exclusion IDs or operational rule cannot be recovered from supplementary material, code, or direct author clarification, state that the original exclusion decision is not exactly reproducible from the published methods.

## Status

**SOURCE-PAPER RECONCILIATION: PARTIAL / IDENTITIES AND RULE UNRESOLVED.**

This note is a source reconciliation record, not a motion-policy preregistration and not evidence that any participant should be excluded from IR1.2.

## Current execution context

The 2026-12-22 IR1.2 cohort workflow is running from main commit `77ef49b5afd4ff44a79605cd33724c332f2ee241` (Actions run 50970505021). At the latest check, four matrix jobs had completed setup, tests, exact OpenNeuro v1.0.1 retrieval, volume splitting, and SPM12 installation, and were executing source-matched preprocessing; 27 jobs remained queued. No cohort QC result or neural outcome was available at that check.
