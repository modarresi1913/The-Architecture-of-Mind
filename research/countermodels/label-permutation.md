# Label-Permutation Countermodel (Proposition P.17)

## Stable identifier

`CM-LABEL-PERM` (Countermodel, Label Permutation)

**Status:** PROVED-IN-FRAMEWORK
**Target hypotheses:** [`../hypotheses/CDG-CBG.md`](../hypotheses/CDG-CBG.md), [`../hypotheses/RIEI.md`](../hypotheses/RIEI.md), [`../hypotheses/URP.md`](../hypotheses/URP.md), [`../hypotheses/PII.md`](../hypotheses/PII.md), [`../hypotheses/CTI.md`](../hypotheses/CTI.md)

---

## Statement

Let $E$ be a nonempty finite set of physically specified episodes and $P$ a set of at least two phenomenal labels. Suppose all admissibility conditions for a map $b: E \to P$ depend only on the physical episodes and on equality or inequality of phenomenal labels, but on no independently fixed phenomenal reference.

Then for any admissible $b$ and any permutation $\sigma$ of $P$, the map $\sigma \circ b$ is also admissible.

Consequently, these constraints alone cannot select which phenomenal label corresponds to a given physical episode.

---

## Proof

A permutation is bijective, so $b(e_1) = b(e_2)$ if and only if $\sigma(b(e_1)) = \sigma(b(e_2))$; likewise inequality is preserved. Physical predicates are unchanged because the domain episodes have not changed. Therefore every stipulated admissibility condition has the same truth value for $b$ and $\sigma \circ b$. If $b$ assigns at least one label, a permutation exchanging that label with a different one changes its assignment while preserving admissibility. ∎

---

## Scope

- This is a formal result about a specified formal language.
- It does not apply if constraints include independently justified phenomenal anchors, richer qualitative relations not preserved by the permutation, or an identity principle that already fixes the cross-domain assignment.
- It is not a proof that real phenomenal qualities are interchangeable.

---

## What it shows

Purely physical constraints plus an unlabeled similarity geometry cannot fix absolute qualitative character. An asymmetric phenomenal anchor is required to defeat the permutation.

---

## Status

**PROVED-IN-FRAMEWORK** (symmetry argument).

---

## Cross-references

- [`../hypotheses/CDG-CBG.md`](../hypotheses/CDG-CBG.md)
- [`../hypotheses/RIEI.md`](../hypotheses/RIEI.md)
- [`../explananda/E2-qualitative-character/E2-qualitative-character.md`](../explananda/E2-qualitative-character/E2-qualitative-character.md)
