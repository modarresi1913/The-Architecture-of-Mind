# Theorem 8.9 — Status

## Stable identifier

`THM-8.9-STATUS`

**Status (unrestricted form):** **OPEN / NOT PROVED**
**Status (restricted static-selector form):** PROVED-IN-FRAMEWORK

---

## The unrestricted claim (historical)

> **Theorem 8.9 (Conditional Negative Theorem).** Under (Posr ∧ IC), no structural system possesses an endogenous indexical anchor. Every anchor selection is either (a) describable within the language of (S, F, history) — failing condition (ii′) by parameter-ladenness — or (b) exogenous to S — failing the endogeneity requirement.

---

## Why the unrestricted form is OPEN

The recorded proof covers only **static descriptive selectors**. The Static Choice Dilemma (Proposition 8.5) restricts selectors to static descriptive mechanisms internal to S. The theorem, however, quantifies over every endogenous anchor.

Closing that step would require either:

1. An explicit exhaustiveness premise excluding dynamic, embodied, historical, and causally indexical selectors.
2. A proof that each such selector falls into one of the stated cases.

Neither has been supplied.

---

## The BZ-048 counterexample

A two-node history-sensitive selector defeats the attempted generalization:

- $X = \{0, 1\}$, with $G = C_2$ exchanging the components.
- Histories $H = \{(1, 0), (0, 1)\}$, recording which component received an earlier local event.
- The selector $a(h)$ = the unique component with history value 1.
- This is computable solely from recorded local events and satisfies $a(g \cdot h) = g \cdot a(h)$ under exchange.
- It is unique on both histories.

The static argument does not exhaust selectors whose input includes independently generated asymmetry.

**Critical qualification:** This counterexample does not produce an indexically anchored point under Definition 8.4. Once the actual history is admitted into the full language of $M$, the selected component becomes distinguishable, and condition (ii′) fails. The counterexample refutes only the unsupported inference that every endogenous selector must be static or externally named.

---

## The restricted form (PROVED-IN-FRAMEWORK)

The Static Choice Dilemma (Proposition 8.5) proves an obstruction only for **static, descriptive, equivariant selectors** under a particular interpretation of essential indexicality. This restricted result is valid.

---

## Six specification requirements for resolution

To close or correctly narrow the unrestricted theorem, the following must be specified:

1. **System class.** Which physical systems are in the theorem's scope.
2. **Selector information.** Including history and interventions available to the selector.
3. **Dynamics and memory.** Whether the selector can use temporal information.
4. **Symmetry group after language fix.** Which symmetries remain after the language is fixed.
5. **Selector class.** Including stochastic, relational, and multi-valued selectors.
6. **Individuation target.** What the selector is supposed to pick out.

---

## Implications for the tetralemma

The binding tetralemma (Corollary 8.11) depends on Theorem 8.9. Since the unrestricted theorem is OPEN, the tetralemma is **CONDITIONAL**: its disjunction is classically valid if its premises are granted, but the negative theorem premise is not established.

The tetralemma should be read as a **conditional map of the option space**, not as a forced metaphysical verdict.

---

## Required for resolution (one of)

1. A proof covering dynamic, embodied, historical, and causally indexical selectors.
2. A principled permanent narrowing of the theorem's quantifier domain, with the six specification requirements stated explicitly.
3. A dynamic-selector counterexample to any narrowed wording — refuting the theorem and converting it to a permanent impossibility result.

---

## Cross-references

- [`../hypotheses/L-prime.md`](../hypotheses/L-prime.md)
- [`../explananda/E3-subject-and-perspective/E3-subject-and-perspective.md`](../explananda/E3-subject-and-perspective/E3-subject-and-perspective.md)
- [`../countermodels/`](../countermodels/)
- [`../../evidence/current-status-ledger.md`](../../evidence/current-status-ledger.md)
