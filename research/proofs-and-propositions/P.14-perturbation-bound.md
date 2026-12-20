# Proposition P.14 — Finite-Kernel Perturbation Bound

## Stable identifier
`THM-P14`

## Status
**PROVED-IN-FRAMEWORK (Lipschitz bound)**

## Statement
Let $A$ be finite and $U$ be a common finite nonempty intervention set. For each $u\in U$, state $x$, and coordinate $i\in A$, let $K_i^u(\cdot\mid x)$ and $\widetilde K_i^u(\cdot\mid x)$ be the one-coordinate next-state marginal distributions on the same finite state alphabet. Suppose
$$\sup_{u\in U,\,x,\,i\in A}\left\|K_i^u(\cdot\mid x)-\widetilde K_i^u(\cdot\mid x)\right\|_{TV}\le\delta.$$
Then, using the definition in [Jcut-definition.md](Jcut-definition.md),
$$\left|J_{\mathrm{cut}}(K)-J_{\mathrm{cut}}(\widetilde K)\right|\le 2|A|(|A|-1)\delta.$$

## Proof
Fix distinct coordinates $i,j$, an intervention $u$, and fixed values of all coordinates other than $j$. For any two values $a,b$ of coordinate $j$, write
$$D=\left\|K_i^u(\cdot\mid x_{-j},a)-K_i^u(\cdot\mid x_{-j},b)\right\|_{TV},$$
and define $\widetilde D$ analogously. By the reverse triangle inequality for a norm,
$$|D-\widetilde D|\le
\left\|K_i^u(\cdot\mid x_{-j},a)-\widetilde K_i^u(\cdot\mid x_{-j},a)\right\|_{TV}
+\left\|K_i^u(\cdot\mid x_{-j},b)-\widetilde K_i^u(\cdot\mid x_{-j},b)\right\|_{TV}
\le2\delta.$$
Taking maxima over the same finite choices of $x_{-j},a,b$ preserves the uniform bound, so
$$|d^u_{i\leftarrow j}(K)-d^u_{i\leftarrow j}(\widetilde K)|\le2\delta.$$

Every directed cut sum contains at most $|A|(|A|-1)$ ordered influence terms. By the triangle inequality, the absolute difference between corresponding cut sums is at most $2|A|(|A|-1)\delta$. The same bound holds for the minimum of the two directed sums, because for finite lists $(a_k)$ and $(b_k)$ with $|a_k-b_k|\le c$ for every $k$, one has $|\min_k a_k-\min_k b_k|\le c$. Applying this fact first to the two directions and all nontrivial cuts, and then to the common finite intervention set $U$, preserves the bound. Hence
$$|J_{\mathrm{cut}}(K)-J_{\mathrm{cut}}(\widetilde K)|\le2|A|(|A|-1)\delta.$$
This proves the claim. $\square$

## Norm convention and scope
The hypothesis is a uniform total-variation bound on each **coordinate marginal conditional kernel**, not on the full joint transition distribution. The result assumes identical state alphabets, coordinate sets, and intervention indexing for the two kernel families. The result is a finite-kernel stability bound; it does not establish that $J_{\mathrm{cut}}$ measures phenomenal integration.

## Cross-references
- [Definition of $J_{\mathrm{cut}}$](Jcut-definition.md)
- [P.13 — Positive Cut Influence](P.13-cut-influence.md)
