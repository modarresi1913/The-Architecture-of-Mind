# $J_{\mathrm{cut}}$ — Formal Definition

## Stable identifier
`DEF-JCUT`

## Status
PROVED-IN-FRAMEWORK (definition)

## Definition
Let $A$ be finite with $|A|\ge 2$. For each $i\in A$, let $\Omega_i$ be a finite nonempty state alphabet, and let $\Omega=\prod_{i\in A}\Omega_i$. Let $U$ be a finite nonempty intervention index set. For each $u\in U$, $K_i^u(\cdot\mid x)$ is the one-coordinate next-state marginal on $\Omega_i$ defined for every $x\in\Omega$ under intervention $u$. These are counterfactual conditional kernels, so the definition requires them to be specified even at states not observed under the unmanipulated dynamics.

For distinct $i, j \in A:
$$d^u_{i \leftarrow j} = \max_{x_{-j}, a, b} \|K^u_i(\cdot \mid x_{-j}, x_j = a) - K^u_i(\cdot \mid x_{-j}, x_j = b)\|_{TV}$$

For $|A| \geq 2$:
$$J_{\mathrm{cut}}(A; U) = \min_{u \in U} \min_{\emptyset \neq B \subsetneq A} \min\left\{ \sum_{i \in B, j \in A \setminus B} d^u_{i \leftarrow j}, \sum_{i \in A \setminus B, j \in B} d^u_{i \leftarrow j} \right\}$$

For a singleton, $J_{\mathrm{cut}} = 0$ by convention.

## Notes
- Finiteness of the alphabets, $A$, and $U$ makes each maximum and minimum an attained finite extremum.
- The first directed cut sum is the weight of edges entering $B$ under the edge convention $j\to i$; the second is the weight of edges leaving $B$.
- The min-based canonical form replaces the earlier RETIRED sum-based definition.
- $J_{\mathrm{cut}}$ has units of total-variation contrast; not normalized across network sizes.

## Cross-references
- [`P.13-cut-influence.md`](P.13-cut-influence.md)
- [`P.14-perturbation-bound.md`](P.14-perturbation-bound.md)
- [`../hypotheses/ISRI.md`](../hypotheses/ISRI.md)
