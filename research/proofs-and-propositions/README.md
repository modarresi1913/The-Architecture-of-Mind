# Proofs and Propositions

This directory holds formal results with their theorem-status register. Each result carries an epistemic-status label from [`../epistemic-status.md`](../epistemic-status.md).

## Contents

- [`theorem-status-register.md`](theorem-status-register.md) — the master register of formal results.
- [`theorem-8.9-status.md`](theorem-8.9-status.md) — the unrestricted negative theorem (OPEN / NOT PROVED).
- [`H.1-conservative-extension.md`](H.1-conservative-extension.md) — Proposition H.1.
- [`P.17-label-permutation.md`](P.17-label-permutation.md) — Proposition P.17.
- [`P.9-ISRI-non-entailment.md`](P.9-ISRI-non-entailment.md) — Proposition P.9.
- [`P.10-vanishing-coupling.md`](P.10-vanishing-coupling.md) — Proposition P.10 (audited finite-model correction).
- [`verify_p10_vanishing_coupling.py`](verify_p10_vanishing_coupling.py) — standard-library executable checks for the P.10 kernel, stationary distribution, characteristic polynomial, influences and cut value.
- [P.10 GitHub Actions workflow](../../.github/workflows/p10-vanishing-coupling.yml) — automated execution of the finite-model checks.
- [`P.13-cut-influence.md`](P.13-cut-influence.md) — Proposition P.13.
- [`P.14-perturbation-bound.md`](P.14-perturbation-bound.md) — Proposition P.14.
- [`J.2-observational-equivalence.md`](J.2-observational-equivalence.md) — Proposition J.2.
- [`BZ-022V.2-definability.md`](BZ-022V.2-definability.md) — T6 (BZ-022V.2), conditional finite-model-theoretic proof using Libkin (2004), Theorem 4.24; finite construction regression included.
- [`BZ-014-interval-correction.md`](BZ-014-interval-correction.md) — the corrected cross-condition interval.
- [`Jcut-definition.md`](Jcut-definition.md) — formal definition of $J_{\mathrm{cut}}$.
- [`vanishing-coupling-correction.md`](vanishing-coupling-correction.md) — historical correction record.

## Status summary

| Result | Status |
|---|---|
| Proposition H.1 (conservative extension) | PROVED-IN-FRAMEWORK |
| Proposition P.17 (label permutation) | PROVED-IN-FRAMEWORK |
| Proposition P.9 (ISRI non-entailment) | PROVED-IN-FRAMEWORK |
| Proposition P.10 (audited finite-model witness) | PROVED-IN-FRAMEWORK (finite mathematical construction) |
| Proposition P.13 (positive cut influence) | PROVED-IN-FRAMEWORK |
| Proposition P.14 (perturbation bound) | PROVED-IN-FRAMEWORK |
| Proposition J.2 (observational equivalence) | PROVED-IN-FRAMEWORK (conditional on screening-off) |
| Theorem T6 (BZ-022V.2) | PROVED-IN-FRAMEWORK (conditional on threshold-Hanf Theorem 4.24) |
| Theorem 3.1 (invariance) | PROVED-IN-FRAMEWORK |
| Theorem 4.1 (bounded self-model) | PROVED-IN-FRAMEWORK (conditional on equivariance) |
| BZ-014 interval correction | COMPUTED-UNVERIFIED (internal recomputation; no independent rerun) |
| BZ-253 GLM design feasibility | COMPUTED-UNVERIFIED (internal computation; no independent rerun) |
| Theorem 8.9 (unrestricted) | **OPEN / NOT PROVED** |
| 16×16 boundary computation | **COMPUTED-UNVERIFIED** |
