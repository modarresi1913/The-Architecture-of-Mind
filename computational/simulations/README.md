# Simulations

This directory holds simulation records and reproducibility packages.

## Current simulations

- [`16x16-boundary-map.md`](16x16-boundary-map.md) — the 16×16 boundary computation (COMPUTED-UNVERIFIED).
- [`BZ-293-benchmark.md`](BZ-293-benchmark.md) — synthetic benchmark (UNVERIFIED-IN-SOURCE).
- [`BZ-298-mahalanobis.md`](BZ-298-mahalanobis.md) — Mahalanobis schedules (UNVERIFIED-IN-SOURCE).
- [`BZ-301-rbf-ood.md`](BZ-301-rbf-ood.md) — RBF OOD detection (UNVERIFIED-IN-SOURCE).

## Status

All current simulations are COMPUTED-UNVERIFIED or UNVERIFIED-IN-SOURCE. No simulation is promoted to REPLICATED without the full reproducibility package.

## Reproducibility package requirement

For each simulation to be promoted to REPLICATED:

1. Source code with version pin
2. Execution environment
3. Input data with hashes
4. Random seeds
5. Raw outputs
6. Unit tests
7. Counterexample search
8. Independent rerun
