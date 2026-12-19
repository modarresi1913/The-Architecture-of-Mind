# Experiment 002 — Relabeling invariance and intervention-basis sensitivity

**Status:** COMPLETED — exploratory computational test.  
**Scope:** 64 directed, unweighted, loop-free three-node graphs; three update rules; five temporal horizons; all six node permutations.

## Question

Does the intervention-response distinguishability statistic remain invariant under node relabeling when the intervention basis is transformed with the network? How sensitive is it to restricting interventions to a single node?

## Design

For each graph and update rule, compute the mean normalized Hamming distance between response signatures under two intervention designs:

1. **Full basis:** clamp each node to 0 and 1, in turn.
2. **Single-node basis:** clamp only one selected node, repeated separately for each of the three possible nodes.

Temporal horizons: 1, 2, 3, 5, and 8 steps. For the relabeling test, transform the adjacency matrix and retain the complete intervention basis. This produces 5,760 graph/permutation/rule/horizon comparisons.

## Results

The maximum absolute deviation under relabeling was **1.67 × 10⁻¹⁶**; there were **zero deviations above 10⁻¹²**. The full-basis statistic is therefore numerically invariant under node relabeling in this finite model.

The intervention basis matters substantially at longer horizons. Mean range across the three single-node intervention choices:

| Rule | Horizon 1 | Horizon 5 | Horizon 8 |
|---|---:|---:|---:|
| OR | 0.0603 | 0.1091 | 0.1154 |
| Parity | ~0 | 0.2054 | 0.2321 |
| Majority | ~0 | 0.2038 | 0.2299 |

At horizon 8, the maximum single-node basis range reached 0.2061 for OR and 0.3333 for parity and majority. Thus, a reported distinguishability value can depend materially on which node is made intervention-accessible.

## Interpretation

Two limited conclusions follow:

1. The full-basis statistic respects node-label symmetry to numerical precision. This is a desirable mathematical consistency property, not evidence for a phenomenal invariant.
2. Restricted intervention access changes the measured quantity. Any proposed physical principle must specify the intervention algebra or demonstrate that its predictions are invariant across physically justified intervention bases.

The statistic remains a simulator-defined response distance. It is not a measure of consciousness, experience, or phenomenality. Neither necessity nor sufficiency for any of E1, E2, or E3 has been established.

## Next step

Move beyond graph automorphism counts and response-distance averages. Define an intervention-equivalence relation over systems, characterize its invariants, and construct matched counterexamples: systems with the same intervention-response profile but different candidate symmetry structure, and systems with the same symmetry structure but different intervention-response profiles. The next candidate must survive changes of encoding, intervention basis, and temporal horizon before any phenomenal interpretation is considered.

## Reproducibility

Run `python experiment_002.py` with Python 3, NumPy, and pandas. The script generates condition-level and summary CSV files in this directory.