# ISRI Vanishing-Coupling Witness (Proposition P.10, corrected)

## Stable identifier

`CM-ISRI-VC` (Countermodel, ISRI, Vanishing Coupling)

**Status:** PROVED-IN-FRAMEWORK (countermodel)
**Target hypothesis:** [`../hypotheses/ISRI.md`](../hypotheses/ISRI.md)

---

## The countermodel

Take two binary components $X_1, X_2 \in \{0, 1\}$ and $0 < \varepsilon < 1/2$. Given the old state $x$, update the two coordinates independently with:

$$\Pr(X_1^{t+1} = 1 \mid x) = 1 - \varepsilon + \varepsilon x_2, \quad \Pr(X_2^{t+1} = 1 \mid x) = 1 - \varepsilon + \varepsilon x_1.$$

Every one-step transition between the four joint states has positive probability. The chain is irreducible and aperiodic, with a unique stationary distribution and a strictly positive spectral gap. Both directed influences are nonzero for every $\varepsilon > 0$, so the influence graph is strongly connected.

Yet the total-variation distance between the next-step Bernoulli marginal for component 1 under $x_2 = 0$ versus $x_2 = 1$ is exactly $\varepsilon$; same for component 2. Letting $\varepsilon \to 0$ makes both influences arbitrarily small while the qualitative conditions (strong connectivity, positive spectral gap) remain satisfied.

**Corrected $J_{\mathrm{cut}}$ value:** $J_{\mathrm{cut}} = 2\varepsilon$ (not $\varepsilon$, as in the earlier RETIRED version).

---

## What it shows

Strong connectivity and a strictly positive spectral gap, by themselves, imply no uniform strictly positive lower bound on intercomponent causal influence. The qualitative ISRI conditions can be satisfied with arbitrarily weak coupling.

---

## Scope

- The example uses the observational transition kernel, or an intervention family that preserves both dependencies.
- It does not satisfy the closure condition under arbitrary edge-deleting hard interventions.
- It does not establish $J(A) > \theta$: $J$ and $\theta$ remain unspecified in the ISRI proposal.
- It demonstrates that the stated qualitative ingredients of $C(A)$ alone do not enforce robust coupling.

---

## Status

**PROVED-IN-FRAMEWORK.** The corrected family is verified by direct computation.

---

## Historical note

The earlier vanishing-coupling family ($1 - \varepsilon + \varepsilon x_2, 1 - \varepsilon + \varepsilon x_1$) was **RETIRED** after audit (absorbing-state defect). The corrected family has $J_{\mathrm{cut}} = 2\varepsilon$, not $\varepsilon$. See [`../proofs-and-propositions/vanishing-coupling-correction.md`](../proofs-and-propositions/vanishing-coupling-correction.md).

---

## Cross-references

- [`../hypotheses/ISRI.md`](../hypotheses/ISRI.md)
- [`../proofs-and-propositions/Jcut-definition.md`](../proofs-and-propositions/Jcut-definition.md)
- [`../proofs-and-propositions/vanishing-coupling-correction.md`](../proofs-and-propositions/vanishing-coupling-correction.md)
