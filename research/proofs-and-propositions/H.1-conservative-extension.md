# Proposition H.1 — Free-Predicate Underdetermination

## Stable identifier
`THM-H1`

## Status
PROVED-IN-FRAMEWORK (model-theoretic)

## Statement
Let $\mathcal{L}_P$ be a physical language, $T$ a satisfiable $\mathcal{L}_P$-theory, and $E$ a fresh phenomenal predicate absent from $T$. For any model $M \models T$ with nonempty domain, expansions interpreting $E$ as the empty set and as the full domain both satisfy $T$. Therefore $T$ alone does not entail $E(a)$ nor its negation.

## Proof
Let $M$ be any model of $T$ with nonempty domain $D$. Since $E$ is not in the language $\mathcal L_P$ of $T$, expand $M$ to two structures in the larger language $\mathcal L_P\cup\{E\}$ without changing the domain or the interpretation of any symbol in $\mathcal L_P$. In the first expansion set $E^{M_0}=\varnothing$; in the second set $E^{M_1}=D$. Satisfaction of every sentence in $T$ is unchanged by either expansion, because no sentence in $T$ contains $E$. Hence both expansions satisfy $T$. For any assignment $g$ and any variable $x$ assigned an element of $D$, $E(x)$ is false in $M_0$ and true in $M_1$. Thus neither $T\models E(x)$ nor $T\models\neg E(x)$ (under the usual all-assignments semantics for free variables). $\square$

## Scope
Model-theoretic non-entailment. Does NOT establish metaphysical zombies, dualism, or impossibility of physical explanation.

## Cross-references
- [`../countermodels/conservative-extension-barrier.md`](../countermodels/conservative-extension-barrier.md)
- [`../hypotheses/H-ID.md`](../hypotheses/H-ID.md)
