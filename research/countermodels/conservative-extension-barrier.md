# Conservative-Extension Barrier (Proposition H.1)

## Stable identifier

`CM-CONS-EXT` (Countermodel, Conservative Extension)

**Status:** PROVED-IN-FRAMEWORK (model-theoretic)
**Target hypotheses:** all bridge candidates that rely on physical description alone.

---

## Statement

Let $\mathcal{L}_P$ be a physical language, $T$ a satisfiable $\mathcal{L}_P$-theory, and $E$ a fresh phenomenal predicate absent from the nonlogical vocabulary of $T$. Suppose $T$ contains no axioms connecting $E$ to its $\mathcal{L}_P$-vocabulary.

For any model $M \models T$ with a nonempty domain, interpret $E$ as the empty set in one expansion and as the whole domain in another. Both expansions satisfy $T$, but disagree on $E(a)$ for any named or selected $a$ in the domain.

Therefore $T$ alone entails neither $E(a)$ nor its negation, under the stated assumptions.

---

## Proof

Choose any model $M \models T$. Keep its domain, functions, relations, and all interpretations of $\mathcal{L}_P$ fixed. Interpret the new predicate $E$ first as the entire relevant domain and then as the empty set (or, for a zero-place predicate, as true and false). Both expansions have the same $\mathcal{L}_P$ reduct and hence satisfy every sentence of $T$, while disagreeing on $E$. Thus the structural theory alone does not settle the added predicate. ∎

---

## Scope and limitations

- This is a model-theoretic non-entailment result about an unconstrained added predicate.
- It does **not** establish philosophical zombies, dualism, the metaphysical possibility of experience-free physical duplicates, or a universal impossibility of physical explanation.
- A physicalist can reject the independence of $E$ by adding identity, realization, or necessitation principles; those principles must be stated and defended.
- The result identifies the burden; it does not settle the metaphysics.

---

## What it shows

A physical theory stated in a language leaving phenomenal interpretation unconstrained need not entail a phenomenal predicate. The bridge principle must be supplied independently.

---

## Status

**PROVED-IN-FRAMEWORK** (model-theoretic).

---

## Cross-references

- [`../hypotheses/H-ID.md`](../hypotheses/H-ID.md)
- [`../hypotheses/H-LAW.md`](../hypotheses/H-LAW.md)
- [`../hypotheses/SIP.md`](../hypotheses/SIP.md)
- [`../explananda/E1-presence/E1-presence.md`](../explananda/E1-presence/E1-presence.md)
