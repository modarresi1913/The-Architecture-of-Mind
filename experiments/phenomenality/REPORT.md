# Experiment 001 — Symmetry breaking and causal distinguishability

**Status:** completed exploratory computational test  
**Scope:** exhaustive enumeration of all 64 directed, unweighted, loop-free graphs on three nodes, under three deterministic Boolean update rules (192 graph/rule conditions).

## Question

Does lower structural symmetry (a smaller graph automorphism group) by itself imply greater causal distinguishability under interventions?

## Operationalization

For each graph, enumerate its eight binary initial states. For each initial state, intervene by clamping each of the three nodes to 0 and 1, evolve the network for five steps, and concatenate all resulting trajectories into a response signature.

Causal distinguishability D is the mean normalized Hamming distance between response signatures for all 28 pairs of initial states. This is an operational property of this simulator, not a measure of consciousness or phenomenal character.

Structural symmetry is measured by the number of node permutations preserving the directed adjacency matrix. The three update rules are OR-with-state-retention, parity, and majority-with-tie-retention.

## Results

Across 64 graphs per update rule:

| Update rule | Pearson r: automorphism count vs D | Spearman rho |
|---|---:|---:|
| OR | 0.0459 | 0.0281 |
| Parity | 0.2053 | 0.1059 |
| Majority | 0.2181 | 0.1256 |

The relationship is weak and rule-dependent. In the OR model, the Pearson association is nearly zero. More importantly, highly symmetric graphs can have either high or low D: the empty graph and the complete directed graph both have six automorphisms but D values of 0.3810 and 0.1000 respectively under the OR rule.

## Interpretation

This experiment does **not** support a simple monotonic principle that symmetry breaking produces greater causal distinguishability. It also does not establish that symmetry is irrelevant: the result depends on the dynamics, and the graph is only a three-node toy system.

The defensible conclusion is narrower: **automorphism-group size alone is not a sufficient statistic for intervention-based causal distinguishability in this model class.** Any serious candidate principle must include dynamical and intervention structure, not merely a count of residual symmetries.

## Falsification boundary and limitations

1. Three nodes and binary states are far too small to support claims about biological cognition or phenomenal experience.
2. The update rules are hand-selected and deterministic; stochastic, continuous, weighted, delayed, and adaptive dynamics are not covered.
3. D depends on the chosen intervention set, horizon, and signature metric. Alternative operationalizations may change the result.
4. No phenomenal variable is measured or derived. Therefore this experiment says nothing directly about whether any system has experience.
5. The experiment tests a weak structural conjecture, not a necessary-and-sufficient bridge principle.

## Next decisive computational test

Hold the intervention-response profile approximately fixed while varying residual symmetry, and conversely hold automorphism count fixed while varying causal response structure. Then test whether any candidate invariant survives changes in encoding, node relabeling, intervention basis, update rule, and temporal horizon. Only after a nontrivial invariant survives these controls should it be considered as a candidate physical condition for E1, E2, or E3.

## Reproducibility

Run:

```bash
python run_experiment.py
```

Dependencies: `numpy`, `pandas`. The script writes the full 192-condition table and two summaries to CSV.