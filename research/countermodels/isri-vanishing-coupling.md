# ISRI Vanishing-Coupling Witness (Proposition P.10, audited correction)

## Stable identifier
`CM-ISRI-VC` (Countermodel, ISRI, Vanishing Coupling)

**Status:** PROVED-IN-FRAMEWORK (finite mathematical countermodel; not a consciousness result)  
**Target hypothesis:** [ISRI](../hypotheses/ISRI.md)  
**Formal statement:** [P.10](../proofs-and-propositions/P.10-vanishing-coupling.md)

---

## 1. Kernel

Let $X_1,X_2\in\{0,1\}$ and $0<\varepsilon<1/2$. Given the old state $x=(x_1,x_2)$, update the coordinates conditionally independently:
$$p_1(x)=\Pr(X'_1=1\mid x)=\frac12+\varepsilon(2x_2-1),$$
$$p_2(x)=\Pr(X'_2=1\mid x)=\frac12+\varepsilon(2x_1-1).$$

Write $r=1/2-\varepsilon$ and $s=1/2+\varepsilon$. In state order $(00,01,10,11)$:
$$
P_\varepsilon=\begin{pmatrix}
r^2&rs&rs&s^2\\
rs&r^2&s^2&rs\\
rs&s^2&r^2&rs\\
r^2&rs&rs&s^2
\end{pmatrix}.
$$
Every entry is strictly positive. Hence the finite chain is irreducible and aperiodic and has a unique stationary distribution.

## 2. Exact stationary and spectral results

The stationary distribution is
$$\pi_\varepsilon=(1/4-\varepsilon/2,\;1/4,\;1/4,\;1/4+\varepsilon/2).$$
The eigenvalues are $1,0,4\varepsilon^2,-2\varepsilon$. With the absolute-eigenvalue convention, the spectral gap is $1-2\varepsilon$, strictly positive for every $0<\varepsilon<1/2$.

## 3. Directed influences and cut value

For a Bernoulli distribution, total-variation distance equals the absolute difference in its success probabilities. Flipping $x_2$ changes $p_1$ from $r$ to $s$, and flipping $x_1$ changes $p_2$ from $r$ to $s$. Therefore
$$d_{1\leftarrow2}=d_{2\leftarrow1}=s-r=2\varepsilon.$$
For $A=\{1,2\}$ the two directed cut sums are each $2\varepsilon$, so the canonical min-cut definition yields
$$J_{\mathrm{cut}}(A)=2\varepsilon.$$

Thus $J_{\mathrm{cut}}\to0$ as $\varepsilon\to0^+$, even though every member of the family has a strongly connected influence graph, a strictly positive transition matrix, and a positive spectral gap. Qualitative conditions alone therefore supply no uniform positive lower bound on cut influence.

## 4. What it shows and does not show

**Shows:** the qualitative conditions of strong connectivity and positive spectral gap do not entail robust or uniformly bounded-away-from-zero causal coupling.

**Does not show:** that $J_{\mathrm{cut}}$ is a measure of phenomenal integration, that the system is conscious, or that ISRI is a correct psychophysical identity. ISRI's bridge remains conjectural.

## 5. Reproducibility

Run `python research/proofs-and-propositions/verify_p10_vanishing_coupling.py`. The standard-library verification checks the exact matrix, positivity, stochasticity, stationary distribution, eigenvalues, spectral gap, directed influences, cut value, and vanishing-coupling sequence. The same test is run in CI.

## 6. Historical note

The former family
$$p_1=1-\varepsilon+\varepsilon x_2,\qquad p_2=1-\varepsilon+\varepsilon x_1$$
is **RETIRED**. At state $11$ it has an absorbing state, so it is not irreducible and does not have a strictly positive transition matrix. Under the current definition it also gives $J_{\mathrm{cut}}=\varepsilon$, not $2\varepsilon$. No claim in this record relies on that family.

## Cross-references
- [ISRI hypothesis](../hypotheses/ISRI.md)
- [$J_{\mathrm{cut}}$ definition](../proofs-and-propositions/Jcut-definition.md)
- [P.10](../proofs-and-propositions/P.10-vanishing-coupling.md)
- [Historical correction record](../proofs-and-propositions/vanishing-coupling-correction.md)
