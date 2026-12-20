# Proposition P.10 — Vanishing-Coupling Witness (audited correction)

## Stable identifier
`THM-P10`

## Status
**PROVED-IN-FRAMEWORK (finite two-bit Markov model; see executable verification).**

## Statement
For every $0<\varepsilon<1/2$, there exists a two-bit, strictly positive, irreducible, aperiodic Markov transition kernel whose two directed one-step influences are both $2\varepsilon$, and whose canonical cut influence is
$$J_{\mathrm{cut}}=2\varepsilon.$$
Consequently, strong connectivity and a strictly positive spectral gap do not imply any uniform positive lower bound on causal cut influence across this family.

## Kernel
Given $x=(x_1,x_2)\in\{0,1\}^2$, update coordinates conditionally independently:
$$p_1(x)=\Pr(X'_1=1\mid x)=\frac12+\varepsilon(2x_2-1),$$
$$p_2(x)=\Pr(X'_2=1\mid x)=\frac12+\varepsilon(2x_1-1).$$

## Exact consequences
In state order $(00,01,10,11)$, put $r=1/2-\varepsilon$ and $s=1/2+\varepsilon$. The transition matrix is
$$
P_\varepsilon=\begin{pmatrix}
r^2&rs&rs&s^2\\
rs&r^2&s^2&rs\\
rs&s^2&r^2&rs\\
r^2&rs&rs&s^2
\end{pmatrix}.
$$
Every entry is strictly positive because $r,s>0$. Thus the finite chain is irreducible and aperiodic and has a unique stationary distribution. Direct calculation gives
$$
\pi_\varepsilon=(1/4-\varepsilon/2,\;1/4,\;1/4,\;1/4+\varepsilon/2).
$$
The eigenvalues are $1,0,4\varepsilon^2,-2\varepsilon$. Under the absolute-eigenvalue convention, the spectral gap is $1-2\varepsilon>0$ for the stated range.

Changing the source bit of either coordinate changes its Bernoulli parameter from $r$ to $s$, so
$$d_{1\leftarrow2}=d_{2\leftarrow1}=|s-r|=2\varepsilon.$$
For the two-node set with singleton intervention family $U=\{u_0\}$ given by this kernel, the only nontrivial bipartition has one directed influence in each direction. Under the min-of-directed-cut-sums definition,
$$J_{\mathrm{cut}}=\min\{2\varepsilon,2\varepsilon\}=2\varepsilon.$$

As $\varepsilon\to0^+$, $J_{\mathrm{cut}}\to0$, while for every positive $\varepsilon$ the influence graph remains strongly connected, all transitions remain positive, and the spectral gap remains positive. There is no uniform positive lower bound.

## Scope and limitations
- This is a finite mathematical counterexample to an inference from qualitative recurrence/connectivity conditions to a uniform positive coupling bound.
- It does not show that any such system is conscious or phenomenal.
- The result is relative to the stated intervention family and the specified one-step marginal total-variation influence.
- The stationary distribution and spectral gap are properties of this kernel; they do not establish phenomenal integration.

## Reproducibility
Run:
`python research/proofs-and-propositions/verify_p10_vanishing_coupling.py`
The script checks positivity, row sums, the stationary distribution, the eigenvalue formula, both directed influences, the cut value, and convergence to zero over a parameter grid. GitHub Actions runs the same script.

## Historical correction
The former family $p_i=1-\varepsilon+\varepsilon x_j$ is **RETIRED**: it has an absorbing state at $11$, is not irreducible, and gives $J_{\mathrm{cut}}=\varepsilon$ under the current definition. It must not be cited as the current witness.

## Cross-references
- [Countermodel CM-ISRI-VC](../countermodels/isri-vanishing-coupling.md)
- [Definition of $J_{\mathrm{cut}}$](Jcut-definition.md)
- [P.13 — Positive Cut Influence](P.13-cut-influence.md)
- [P.14 — Finite-Kernel Perturbation Bound](P.14-perturbation-bound.md)
- [Historical correction record](vanishing-coupling-correction.md)
