# Project Phenomenality — Computational Experiments

This directory contains an exploratory, reproducible computational research track investigating whether physical symmetry, symmetry breaking, and causal structure can jointly constrain candidate physical conditions relevant to phenomenality.

## Experiment 001

**Question:** Does lower structural symmetry (smaller graph automorphism group) by itself imply greater intervention-based causal distinguishability?

**Status:** COMPLETED — exploratory computational test.

- Exhaustively enumerates all 64 directed, unweighted, loop-free graphs on three nodes.
- Evaluates three deterministic Boolean update rules (OR, parity, majority).
- Total: 192 graph/rule conditions.
- Reports causal distinguishability under a defined intervention-response signature.

The result is negative for the simple monotonic conjecture: automorphism count has weak, rule-dependent association with the operational distinguishability measure. This does not establish that symmetry is irrelevant and says nothing directly about phenomenal experience.

## Files

- `run_experiment.py` — executable source.
- `REPORT.md` — methods, results, limitations, and next test.
- `group_summary.csv` — grouped descriptive results.
- `sensitivity_summary.csv` — correlation summaries.

The script also generates `all_192_conditions.csv` locally when rerun; the full generated table is not currently tracked in this repository.

## Reproduction

Dependencies: Python 3, NumPy, pandas.

```bash
python run_experiment.py
```

The script writes the full condition-level table and two summaries into the same directory.

## Scientific boundary

The variable `causal_distinguishability_D` is a simulator-defined measure. It is not a measure of consciousness, experience, or phenomenality. No physical-to-phenomenal bridge principle is established by this experiment.