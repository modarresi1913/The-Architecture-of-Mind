# Project Phenomenality — Computational Experiments

This directory contains an exploratory, reproducible computational research track investigating whether physical symmetry, symmetry breaking, and causal structure can jointly constrain candidate physical conditions relevant to phenomenality.

## Experiment 001 — Symmetry and causal distinguishability

**Status:** COMPLETED — exploratory computational test.

- Exhaustively enumerates all 64 directed, unweighted, loop-free graphs on three nodes.
- Evaluates three deterministic Boolean update rules (OR, parity, majority).
- Total: 192 graph/rule conditions.
- Finds only weak, rule-dependent association between automorphism count and the simulator's causal distinguishability statistic.

See [REPORT.md](REPORT.md) and [run_experiment.py](run_experiment.py).

## Experiment 002 — Relabeling invariance and intervention-basis sensitivity

**Status:** COMPLETED — exploratory computational test.

- Tests 5,760 graph/permutation/rule/horizon combinations.
- Full intervention-basis distinguishability is invariant under node relabeling to numerical precision (maximum deviation 1.67e-16).
- Restricting interventions to one node can materially change the statistic, especially at longer horizons.

See [EXPERIMENT_002_REPORT.md](EXPERIMENT_002_REPORT.md) and [experiment_002.py](experiment_002.py).

## Reproduction

Dependencies: Python 3, NumPy, pandas.

```bash
python run_experiment.py
python experiment_002.py
```

Each script generates its condition-level CSV and summary outputs locally. The tracked summary tables and reports are included; the larger generated condition-level tables are not currently tracked.

## Scientific boundary

The variables called causal distinguishability are simulator-defined response-distance statistics. They are not measures of consciousness, experience, or phenomenality. Neither experiment establishes a physical-to-phenomenal bridge principle or necessary/sufficient conditions for E1, E2, or E3.