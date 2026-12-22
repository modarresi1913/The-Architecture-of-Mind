# IR1.2 descriptive motion review — primary geometry-eligible cohort

**Date:** 2026-12-22  
**Dataset snapshot:** OpenNeuro ds005684 v1.0.1  
**Source commit:** `87ac231ed1d282d5e1e5d1bd7d210e65ae1152a0`  
**Evidence:** `ir1_2_spm12_cohort/cohort-preprocessing-qc-summary.json` and cohort register.

## Scope and estimand

This note summarizes the four-run Power framewise-displacement (FD) values already produced by the outcome-blind SPM12 preprocessing/QC workflow for the 31 primary geometry-eligible participants. For each participant, the reported participant mean is the arithmetic mean of the four run-level mean FD values. The across-participant SD below is the sample SD of those 31 participant means.

FD was computed as:

`sum(abs(delta translations)) + 50 mm × sum(abs(delta rotations in radians))`

Each run has 832 retained volumes and 831 adjacent-volume FD values. Counts above 0.5 mm and 1.0 mm below are descriptive counts from the existing QC outputs, not participant- or run-exclusion rules.

## Cohort-level descriptive result

| Metric | Result |
|---|---:|
| Participants represented | 31 |
| Mean of participant-level four-run mean FD | 0.2140 mm |
| Sample SD across participant means | 0.0565 mm |
| Median participant mean FD | 0.2056 mm |

The source paper reports an across-run average FD of 0.22 (SD 0.06) for all 35 participants. The 31-participant subset summary is numerically close to that published aggregate. This is a descriptive consistency check only: the current cohort omits the four geometry-blocked participants, and the precise averaging/participant inclusion details are not fully equivalent. It does not identify the four motion-excluded participants reported by the paper.

## Highest descriptive motion summaries

| Subject | Mean FD across 4 runs (mm) | Highest run mean FD (mm) | FD values >0.5 mm | FD values >1.0 mm |
|---|---:|---:|---:|---:|
| sub-09 | 0.3988 | 0.4232 | 890 | 66 |
| sub-28 | 0.3171 | 0.3707 | 346 | 35 |
| sub-08 | 0.3000 | 0.3539 | 343 | 66 |
| sub-33 | 0.2758 | 0.3128 | 213 | 0 |
| sub-14 | 0.2710 | 0.2794 | 113 | 1 |
| sub-26 | 0.2505 | 0.2587 | 107 | 6 |

Counts are summed across four runs (3,324 FD frames per participant). They are not censored-volume counts and should not be interpreted as a prespecified exclusion threshold.

## Interpretation and safeguards

1. **sub-09 is a clear descriptive high-motion flag** within this 31-person subset. sub-28 and sub-08 are the next highest by participant mean FD. These observations justify checking their original motion traces and the paper's stated sudden/large-movement descriptions; they do not justify automatic exclusion.
2. The paper reports four participants excluded for excessive head motion but does not publish their IDs or a reproducible numerical rule in the inspected methods text. The present summary cannot reconstruct those identities.
3. The four geometry-blocked participants (sub-02, sub-06, sub-13, sub-19) remain geometry-blocked for direct cross-run voxelwise correspondence only. They are not equated with the paper's four motion exclusions.
4. No FD cutoff, censoring rule, or participant exclusion has been selected from these distributions. Do not tune a rule against neural outcomes.
5. Before neural-outcome analysis, retrieve the original four participants' motion summaries if possible, inspect the full time series and sudden-motion episodes, and seek supplementary code or author clarification for the paper's exclusion identities/rule.
6. If exact source-paper exclusions remain unrecoverable, state that exact participant-level reproduction of the published motion exclusions is not possible from the published methods. Prespecify a transparent IR1.2 primary/sensitivity policy independently, retaining the current all-31 preprocessing cohort as the current QC cohort until that policy is frozen.

## Provenance correction

The cohort QC output previously labelled the invoked preprocessing script as `spm_preprocess_sub01_octave.m`, although the workflow actually invokes `spm_preprocess_subject_octave.m`. The source metadata was corrected and a regression assertion added. Because the QC source is a path trigger of the primary-cohort workflow, the corrected source causes a new outcome-blind QC run; the earlier successful cohort result remains historical evidence and is not silently rewritten.

## Status

**DESCRIPTIVE MOTION REVIEW COMPLETE FOR THE 31-PARTICIPANT QC SUBSET.**  
**PUBLISHED FOUR-PARTICIPANT EXCLUSION IDENTITIES/RULE: UNRESOLVED.**  
**NO PARTICIPANT EXCLUSION POLICY FROZEN; NO NEURAL OUTCOMES ACCESSED.**
