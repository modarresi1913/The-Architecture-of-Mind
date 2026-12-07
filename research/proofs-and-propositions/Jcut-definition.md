# $J_{\mathrm{cut}}$ — Formal Definition

## Stable identifier
`DEF-JCUT`

## Status
PROVED-IN-FRAMEWORK (definition)

## Definition
For distinct $i, j \in A$:
$$d^u_{i \leftarrow j} = \max_{x_{-j}, a, b} \|K^u_i(\cdot \mid x_{-j}, x_j = a) - K^u_i(\cdot \mid x_{-j}, x_j = b)\|_{TV}$$

For $|A| \geq 2$:
$$J_{\mathrm{cut}}(A; U) = \min_{u \in U} \min_{\emptyset \neq B \subsetneq A} \min\left\{ \sum_{i \in B, j \in A \setminus B} d^u_{i \leftarrow j}, \sum_{i \in A \setminus B, j \in B} d^u_{i \leftarrow j} \right\}$$

For a singleton, $J_{\mathrm{cut}} = 0$ by convention.

## Notes
- The min-based canonical form replaces the earlier RETIRED sum-based definition.
- $J_{\mathrm{cut}}$ has units of total-variation contrast; not normalized across network sizes.

## Cross-references
- [`P.13-cut-influence.md`](P.13-cut-influence.md)
- [`P.14-perturbation-bound.md`](P.14-perturbation-bound.md)
- [`../hypotheses/ISRI.md`](../hypotheses/ISRI.md)
