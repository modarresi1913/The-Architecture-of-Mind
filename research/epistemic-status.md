# Epistemic Status System

This document defines the controlled vocabulary of epistemic-status labels used throughout this repository. Every scientific claim, hypothesis record, and formal result must carry a status from this vocabulary. Vague labels such as "validated", "confirmed", or "scientifically proven" are not acceptable without specifying exactly what was established and how.

---

## Primary status labels

### PROVED-IN-FRAMEWORK

A result that follows by valid deduction from explicitly stated formal assumptions.

- **What it establishes:** the conclusion is a logical consequence of the premises.
- **What it does NOT establish:** that the premises are true, that the framework captures physical reality accurately, or that the conclusion holds metaphysically.
- **Promotion requirement:** none beyond the proof itself; the assumptions remain the load-bearing element.
- **Example:** the conservative-extension barrier (Proposition H.1) is PROVED-IN-FRAMEWORK: given a satisfiable physical theory $T$ in a language $\mathcal{L}$ and a fresh predicate $E$ unconstrained by $T$, both $E = \emptyset$ and $E = D$ expansions of a model $M \models T$ satisfy $T$.

### REPLICATED

A result that has been independently reproduced from preserved artifacts (code, data, hashes, outputs) by a party other than the original analyst.

- **What it establishes:** the result is reproducible under the documented procedure.
- **What it does NOT establish:** that the result is correct in any deeper metaphysical sense, or that the procedure itself is sound.
- **Promotion requirement:** independent rerun with preserved artifacts and hash verification.
- **Example:** No result is currently labelled REPLICATED in the formal/computational register. BZ-014 and BZ-253 have internal computations but no documented independent rerun, so they remain COMPUTED-UNVERIFIED.

### SUPPORTED

A result for which evidence supports the claim but does not establish it conclusively.

- **What it establishes:** the balance of evidence favors the claim.
- **What it does NOT establish:** the claim itself.
- **Promotion requirement:** stronger evidence, a derivation, or an independent replication.
- **Example:** none in the current program at this label.

### CONDITIONAL

A result that follows only under stated assumptions that remain undefended.

- **What it establishes:** the conclusion is valid if the assumptions hold.
- **What it does NOT establish:** that the assumptions hold.
- **Promotion requirement:** independent defense of the assumptions.
- **Example:** the binding tetralemma is CONDITIONAL: its disjunction is classically valid, but its premises (the unrestricted negative theorem, L′ as a biconditional, the phenomenal datum) are not all independently established.

### CONJECTURAL

A proposal awaiting adequate derivation or evidence.

- **What it establishes:** nothing; it is a candidate.
- **What it does NOT establish:** the proposed relation, identity, or bridge.
- **Promotion requirement:** a derivation, a discriminating empirical prediction, or an independent warrant.
- **Example:** ISRI, CDG/CBG, SIP, ACR, PR, RIEI, URP, PII, CTI are CONJECTURAL bridge candidates.

### OPEN

A problem or question for which no adequate solution or derivation has been supplied.

- **What it establishes:** nothing.
- **What it does NOT establish:** that the problem is unsolvable, only that it is currently unsolved.
- **Promotion requirement:** a solution, a derivation, or a defensible dissolution.
- **Example:** E1 (phenomenal presence), E2 (qualitative character), E3 (subject and perspective), and the unrestricted Theorem 8.9 are OPEN.

### REFUTED

A specified formulation, version, or domain of a claim has been disproven.

- **What it establishes:** the specified formulation is false in the specified domain.
- **What it does NOT establish:** that every possible revision of the claim is false.
- **Promotion requirement:** a counterexample or countermodel within the stated scope.
- **Example:** No current result is used here as a REFUTED theorem. BZ-048 refutes an attempted exhaustiveness inference in the proof strategy for unrestricted Theorem 8.9; it does not itself satisfy the theorem's full target conditions or refute the theorem. The unrestricted theorem therefore remains OPEN / NOT PROVED.

---

## Audit labels (additional)

These labels are used for empirical and computational claims that do not fit the primary philosophical status vocabulary.

| Label | Meaning |
|---|---|
| **PROVISIONAL** | Inherited from project record without preserved artifacts; not independently rerun. |
| **COMPUTED-UNVERIFIED** | Reported as computed in source text; reproducibility package absent. |
| **UNVERIFIED-IN-SOURCE** | Source states a numerical result but supporting files cannot be located. |
| **NOT DONE (explicit)** | Proposed experiment or analysis that was not executed. |
| **RETIRED** | Withdrawn after audit (e.g., erroneous vanishing-coupling family, sum-based cut measure). |
| **SYNTHESIS** | New research developed after the recovered text ends; not recovered original content. |
| **OPEN / NOT AUDITABLE** | A formal claim whose exact definitions, proof, or external theorem application are not exposed sufficiently for repository-level checking. This is not a refutation. |

| **PASS_SCREEN** | A specified mechanical or design-feasibility screen passed within its stated scope. It does not validate scientific assumptions or a hypothesis. |
| **PASS_NUMERICAL_EQUIVALENCE** | Two implementations agree within declared numerical tolerances for the tested inputs. This establishes implementation parity only, not scientific-model validity. |
| **REVIEW_REQUIRED** | Structural checks completed without a hard block, but at least one declared acceptance criterion has not been passed or interpreted. |
| **BLOCKED** | A required input, provenance check, rank condition, or other mandatory gate failed; downstream claims are withheld. |

---

## Prohibited labels

The following labels are prohibited without an explicit specification of what was established and how:

- "validated"
- "confirmed"
- "scientifically proven"
- "established" (without qualification)
- "verified" (without specifying independent rerun)
- "demonstrated" (without specifying the demonstration)

Use the primary labels above instead.

---

## Label discipline rules

1. **Monotonicity.** A claim's status may be promoted only by supplying what the label advertises: a proof for formal claims, an artifact chain for computational claims, an independent rerun for empirical ones.
2. **No silent promotion.** A CONDITIONAL claim does not become PROVED-IN-FRAMEWORK by repetition or restatement.
3. **No silent demotion.** A claim is not REFUTED without a recorded counterexample.
4. **Scope matching.** A PROVED-IN-FRAMEWORK result's scope is exactly the scope of its assumptions. No generalization beyond that scope is licensed.
5. **Source matching.** An empirical claim's status reflects the highest reproducibility tier achieved, not the original claim's stated confidence.
6. **Bridge discipline.** A bridge candidate (L′, ISRI, etc.) is CONJECTURAL until it has an independent warrant; operational success does not promote it.

---

## Cross-references

- Current status assignments: [`evidence/current-status-ledger.md`](../evidence/current-status-ledger.md)
- Reproducibility tiers: [`evidence/evidence-policy.md`](../evidence/evidence-policy.md)
- Source integrity limitations: [`evidence/source-integrity.md`](../evidence/source-integrity.md)
