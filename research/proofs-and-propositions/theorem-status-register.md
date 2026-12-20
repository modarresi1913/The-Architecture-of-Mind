# Theorem Status Register

This register records the epistemic status, assumptions, proof location, and unresolved obligations for every formal result in the research program.

---

## Proved results (PROVED-IN-FRAMEWORK)

| ID | Name | Status | Assumptions | Proof location | Unresolved obligations |
|---|---|---|---|---|---|
| H.1 | Free-predicate underdetermination | PROVED-IN-FRAMEWORK | Satisfiable physical-language theory + fresh predicate E; nonempty domain | `H.1-conservative-extension.md` | Model-theoretic only; not a metaphysical zombie result |
| P.17 | Label permutation | PROVED-IN-FRAMEWORK | Permutation-invariant constraints | App. A.2 | — |
| Thm 3.1 | Invariance theorem | PROVED-IN-FRAMEWORK | Non-rigid relational structure | App. A.3 | — |
| Thm 4.1 | Bounded self-model non-rigidity | PROVED-IN-FRAMEWORK (conditional on equivariance) | Pigeonhole + quotient equivariance | App. A.3 | Equivariance assumption for specified monitor |
| 8.5 | Static choice dilemma | PROVED-IN-FRAMEWORK | Static descriptive internal selector | App. A.4 | — |
| P.2 / 5.4R | Stabilizer obstruction | PROVED-IN-FRAMEWORK | Equivariant selector + group action | App. A.4 | — |
| 5.6R | Orbit selector criterion | PROVED-IN-FRAMEWORK | Group action on H and X | App. A.4 | — |
| BZ-048 | Dynamic counterexample | PROVED-IN-FRAMEWORK (counterexample) | C2 acting on X={0,1} | App. A.5 | — |
| 5.7R | Definability obstruction | PROVED-IN-FRAMEWORK | Automorphism of complete physical structure | App. A.6 | Non-converse for infinite structures |
| P.13 / 8.4R | Positive cut influence | PROVED-IN-FRAMEWORK | Finite vertex set; finite nonempty intervention family; nonnegative directed weights | `P.13-cut-influence.md` | Graph-theoretic only; cut-direction notation aligned to edge convention |
| P.14 / 8.5R | Finite-kernel perturbation bound | PROVED-IN-FRAMEWORK | Uniform TV bound δ on coordinate-marginal conditional kernels; common finite state alphabets and intervention set | `P.14-perturbation-bound.md` | Does not apply from a bound on full joint kernels without an additional argument |
| P.10 / 8.3R | Vanishing-coupling witness (audited finite model) | PROVED-IN-FRAMEWORK | $0<\varepsilon<1/2$; singleton intervention family; conditionally independent symmetric noisy-copy kernel; coordinate-marginal TV influence | `P.10-vanishing-coupling.md`; executable verifier + CI | Mathematical construction checked in CI; not independent replication and does not support a phenomenal bridge |
| P.9 | ISRI non-entailment | PROVED-IN-FRAMEWORK | Nonempty physical model class; ISRI physical conditions; fresh unconstrained E | `P.9-ISRI-non-entailment.md` | Does not rule out a separately motivated bridge axiom |
| 8.9R | Unrestricted law mimicry | PROVED-IN-FRAMEWORK | Identical observable kernels | App. A.13 | — |
| 8.10R | Bridge non-identifiability | PROVED-IN-FRAMEWORK (conditional) | Physical interventions + screening-off | App. A.13 | — |
| 8.11R | Realization-exclusion countermodel | PROVED-IN-FRAMEWORK (countermodel) | CC + SUP + NOD | App. A.14 | — |
| J.2 / 8.8R | Adaptive observational equivalence | PROVED-IN-FRAMEWORK (conditional on screening-off) | Identical conditional kernels + adaptive policy | App. A.12 | Screening-off assumption may be undefended |
| BZ-027 | Closure-subject gap | PROVED-IN-FRAMEWORK | PE optimization + physical vocabulary | App. A.14 | — |
| BZ-282 | Conditional no-uniqueness | PROVED-IN-FRAMEWORK | Identical physical kernels + label symmetry | App. A.15 | — |
| BZ-411 | Symmetry-underdetermination dilemma | PROVED-IN-FRAMEWORK (conditional) | Symmetry group G | App. A.16 | — |
| BZ-413 | Twin-mapping underdetermination | PROVED-IN-FRAMEWORK (conditional) | Twin-mapping transformation | App. A.17 | — |
| T6 (BZ-022V.2) | Finite-state observability | PROVED-IN-FRAMEWORK (conditional on threshold-Hanf Theorem 4.24) | Finite total-function structures; relational graph encoding; Gaifman degree ≤3; radius/threshold supplied by Libkin Theorem 4.24 | `BZ-022V.2-definability.md`; `verify_t6_hanf_construction.py`; CI | Conditional finite-model-theoretic result only; finite-grid regression is not a formal proof or independent peer review; no phenomenal implication |


## Internal recomputations and automated checks (not independent replication)

| ID | Name | Status | Verification | Location |
|---|---|---|---|---|
| BZ-014 | Cross-condition interval correction | COMPUTED-UNVERIFIED | Recomputed by an in-edition script; no independent rerun documented | App. B.1 |
| BZ-253 | GLM design feasibility | COMPUTED-UNVERIFIED | BIDS events and internal rank/condition computation; no independent rerun documented | App. D.2 |
| P.10 | Two-bit finite Markov witness | PROVED-IN-FRAMEWORK (finite mathematical construction) | Automated mathematical consistency checks; not empirical replication | `verify_p10_vanishing_coupling.py` |

## Open or unauditable formal claims

| ID | Name | Status | Required for resolution |
|---|---|---|---|

| Thm 8.9 (unrestricted) | Conditional negative theorem | **OPEN / NOT PROVED** | (1) Proof covering dynamic selectors; OR (2) principled permanent narrowing; OR (3) counterexample to narrowed wording. |

## Conditional results

| ID | Name | Status | Conditions |
|---|---|---|---|
| Cor 8.11 | Binding tetralemma | CONDITIONAL | Negative theorem + L′ biconditional + phenomenal datum (not all independently established) |

## Provisional / unverified results

| ID | Name | Status | Required for promotion |
|---|---|---|---|
| BZ-248 | Behavioral reconstruction statistics | PROVISIONAL / NOT INDEPENDENTLY REPRODUCED | Acquire ds005684 events; resolve scoring decisions; rerun |
| 16×16 boundary computation | Boundary map | COMPUTED-UNVERIFIED | Full reproducibility package (App. C.4) |
| BZ-293 | Synthetic benchmark RMSE | UNVERIFIED-IN-SOURCE | Code, seeds, inputs, outputs |
| BZ-298 | Mahalanobis schedules | UNVERIFIED-IN-SOURCE | Same |
| BZ-301 | RBF OOD detection | UNVERIFIED-IN-SOURCE | Same |

## Conjectural bridges (not theorems)

| ID | Name | Status |
|---|---|---|
| L′ | Indexically anchored fixed-point biconditional | Independent premise, not theorem |
| ISRI | Intervention-stable recurrent integration | CONJECTURAL |
| CDG/CBG | Counterfactual / bridge geometry | CONJECTURAL |
| SIP | Structural identity postulate | CONJECTURAL; primitive psychophysical postulate |
| ACR | Acquaintance and cross-modal reference | CONJECTURAL |
| PR | Physical realization | CONJECTURAL |
| RIEI | Realization-indexed episode identity | CONJECTURAL |
| URP | Unified realization principle | CONJECTURAL |
| PII | Perspectival immanence identity | CONJECTURAL |
| CTI | Constrained token identity | CONJECTURAL |
| Intrinsic-Nature (H1-H5) | Intrinsic-nature alternatives | OPEN (SYNTHESIS analysis delivered) |

## Retired results

| ID | Name | Status | Reason |
|---|---|---|---|
| (earlier vanishing-coupling family) | Vanishing-coupling v1 | RETIRED | Absorbing-state defect; $J_{\mathrm{cut}} = \varepsilon$ incorrect |
| (sum-based cut measure) | J (sum) | RETIRED | Two-node one-directional graph gives positive cut under every cut; fails to characterize strong connectivity |
