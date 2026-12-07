# 16×16 Boundary Computation

## Stable identifier

`SIM-16x16`

**Status:** COMPUTED-UNVERIFIED

---

## Reported result

The source (BZ-044 §8, Observation 8.8) reports an exhaustive computation over the full 16 × 16 grid of ordered initial-state pairs of a 4-bit component, with resource variables (evaluation time $t$, memory depth $T$, report-channel capacity $K$). The reported result is a partition of the enumerated resource space into exactly two regions:

- **Region (a) — indiscernible.** No unique selection is possible.
- **Region (b) — distinguishable and describable.** A unique selection is available and is computable from trajectory data.

The claim is that there is no third region. The region that would house an essential indexical — distinguishable yet indescribable — is reported empty.

---

## Why the result is COMPUTED-UNVERIFIED

The reproducibility package is absent. Specifically, the following are not preserved:

1. Exact 4-bit state space definition
2. Transition function source
3. Definitions of $t$, $T$, $K$
4. Selector class
5. Formal region-membership criterion
6. Search bounds
7. Source code with version pin
8. Execution environment
9. Raw output tables
10. Expected checksums
11. Unit tests covering boundary cases
12. Counterexample search

---

## Required for promotion to REPLICATED

All twelve items above must be supplied, and an independent rerun must reproduce the reported two-region partition.

---

## Scope limitation

Even a verified exhaustive finite search over a fixed component and bounded resources would not establish that all physically realizable systems lack essential indexicals. The latter requires an independently justified reduction or a general proof covering its quantifier domain.

---

## Cross-references

- [`../../research/proofs-and-propositions/theorem-8.9-status.md`](../../research/proofs-and-propositions/theorem-8.9-status.md)
- [`../../evidence/replication-status.csv`](../../evidence/replication-status.csv) (REP-16x16)
- [`../../research/hypotheses/L-prime.md`](../../research/hypotheses/L-prime.md)
