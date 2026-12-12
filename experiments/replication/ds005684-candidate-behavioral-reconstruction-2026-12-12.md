# ds005684 candidate behavioral geometry reconstruction — 2026-12-12

**Status:** Candidate reconstruction executed in GitHub Actions; exact BZ-248/BZ-257 reproduction NOT established.  
**Dataset:** OpenNeuro ds005684 v1.0.1, commit `87ac231ed1d282d5e1e5d1bd7d210e65ae1152a0`  
**Workflow:** https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/48933311153  
**Executable:** `ds005684_behavioral_reanalysis.py`  
**Machine output:** `results/ds005684-event-audit/behavioral-reanalysis.json`

## 1. Candidate estimand

For each participant and each unordered pair of consecutive colors, use the current trial's submitted Report rating, exclude the first trial in every run, map the eight ordered similarity responses to dissimilarity ranks (`+4→0, +3→1, +2→2, +1→3, -1→4, -2→5, -3→6, -4→7`), and average within participant × pair.

The script reports:
- trial-weighted and participant-weighted group means;
- 45 unordered pairs including the nine diagonal/self-pairs;
- 36 off-diagonal pairs only;
- circular hue distance and raw linear hue difference;
- mean individual Pearson and Spearman correlations;
- run 1–2 versus run 3–4 split-half correlations;
- 10,000 participant-bootstrap resamples with fixed seed 20261212.

The 36-pair off-diagonal analysis is the relevant candidate for comparing distinct colors. The 45-pair result is retained as a sensitivity check, not silently substituted for the off-diagonal estimand.

## 2. Dataset counts

| Quantity | Recomputed |
|---|---:|
| Participants | 35 |
| Events TSV files | 140 |
| Sequential transitions after first-trial omission | 11,200 |
| Report trials | 5,565 |
| Valid submitted Report ratings | 5,441 |
| Invalid/alternate-coded Report trials | 124 |
| No_Report trials | 5,635 |
| Diagonal transitions | 618 |

These counts agree with the previously recorded BZ-248 project summary.

## 3. Candidate correlation results

### Distinct-color (36 off-diagonal pairs), circular hue distance

| Statistic | Candidate result | Prior project-record target |
|---|---:|---:|
| Group Spearman | 0.8251 | ≈ 0.835 |
| Group Pearson | 0.8472 | ≈ 0.854 |
| Mean individual Spearman | 0.7594 | ≈ 0.757 |
| Mean individual Pearson | 0.7704 | not separately specified |
| Mean split-half Pearson (runs 1–2 vs 3–4) | 0.8942 | ≈ 0.891 |
| Participant-bootstrap 95% CI for group Spearman | [0.7988, 0.8395] | [0.801, 0.844] |

The candidate values are close to, but do not exactly reproduce, the project-record targets. The small differences are not to be erased by tuning choices.

### Sensitivity: 45 pairs including self-pairs

Including the nine diagonal/self-pairs raises the group correlations to Spearman 0.9075 and Pearson 0.9244, and raises mean individual Spearman to 0.8745. This demonstrates that pair-set definition materially changes the result. It is not interchangeable with the 36 distinct-color-pair analysis.

### Sensitivity: raw linear hue difference

Using `abs(H1-H2)` rather than circular hue distance on the 36 off-diagonal pairs yields much lower correlations (participant-weighted Pearson 0.4163; Spearman 0.5485). This shows that the hue-distance definition must be pinned explicitly; the circular definition is the candidate used for the target comparison.

## 4. Decision

**Partial computational reconstruction only.** The current pipeline reproduces the trial counts and produces correlations close to the prior project summary under a clearly stated candidate estimand. It does not yet establish exact reproduction because the original BZ-248/BZ-257 script, exact aggregation contract, and original raw outputs are not available. The project-record target and this candidate run must remain separate records.

The observed differences are especially informative: including diagonal pairs or changing hue-distance definition substantially changes the estimates. Therefore, a single reported correlation without an explicit pair set and distance metric is under-specified.

## 5. Remaining requirements before promotion

1. Recover the original BZ-248/BZ-257 analysis code or authoritative analysis specification.
2. Resolve whether the target's “45 pairs” includes self-pairs, while preserving the 36 off-diagonal distinct-color pairs separately.
3. Recover the exact hue-distance calculation and the group-level weighting rule.
4. Recover the original bootstrap resampling unit, number of resamples, and interval method.
5. Re-run the exact original estimand and compare all outputs without tuning.
6. Obtain an independent analyst rerun before any REPLICATED status.

## 6. Interpretation boundary

These are behavioral response-geometry statistics against a low-level stimulus hue baseline. They do not establish neural representational geometry, phenomenal geometry, phenomenal presence (E1), qualitative character (E2), subject unity (E3), or a physical-to-phenomenal bridge.
