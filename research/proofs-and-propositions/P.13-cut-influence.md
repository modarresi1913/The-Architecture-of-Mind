# Proposition P.13 — Positive Cut Influence

## Stable identifier
`THM-P13`

## Status
**PROVED-IN-FRAMEWORK**

## Statement
Let $A$ be finite with $|A|\ge2$, and let $U$ be a finite nonempty set of interventions. For each $u\in U$, form the directed graph $G_u=(A,E_u)$ with edge $j\to i$ exactly when $d^u_{i\leftarrow j}>0$, where the influence weights are nonnegative and defined as in [the $J_{\mathrm{cut}}$ definition](Jcut-definition.md). Then
$$J_{\mathrm{cut}}(A;U)>0\quad\Longleftrightarrow\quad G_u\text{ is strongly connected for every }u\in U.$$

## Proof
Fix an intervention $u$. For a nonempty proper subset $B\subset A$, define the outgoing and incoming directed cut weights
$$C_u^{\mathrm{in}}(B)=\sum_{i\in B,\,j\in A\setminus B}d^u_{i\leftarrow j},\qquad
C_u^{\mathrm{out}}(B)=\sum_{i\in A\setminus B,\,j\in B}d^u_{i\leftarrow j}.$$
Because all weights are nonnegative and the edge convention is $j\to i$, $C_u^{\mathrm{in}}(B)>0$ exactly when at least one edge enters $B$ from its complement, and $C_u^{\mathrm{out}}(B)>0$ exactly when at least one edge leaves $B$ for its complement. The superscripts now name the direction relative to $B$ rather than the direction of summation.

A finite directed graph is strongly connected if and only if every nonempty proper vertex subset has at least one edge entering it and at least one edge leaving it. To see the forward direction, if a cut had no entering edge or no leaving edge, a vertex on one side could not reach a vertex on the other side (or vice versa), contradicting strong connectivity. Conversely, if the graph is not strongly connected, its condensation graph has at least two vertices and is a finite directed acyclic graph; a source or sink component gives a nonempty proper union of original vertices with no incoming or no outgoing edge, respectively. Thus the two directed cut weights are both positive for every nontrivial $B$ exactly when $G_u$ is strongly connected.

It follows that, for fixed $u$, the minimum over all nontrivial $B$ of $\min\{C_u^{\mathrm{in}}(B),C_u^{\mathrm{out}}(B)\}$ is positive exactly when $G_u$ is strongly connected: there are finitely many such subsets, so a finite minimum of positive numbers is positive. Finally, $U$ is finite and nonempty. The minimum over $u\in U$ is positive exactly when the preceding quantity is positive for every $u$. This is precisely the definition of $J_{\mathrm{cut}}(A;U)$, proving both directions. $\square$

## Scope
The result concerns finite graphs and finite intervention sets with nonnegative directed influence weights. It is a graph-theoretic characterization, not a claim about phenomenal integration or consciousness.

## Cross-references
- [Definition of $J_{\mathrm{cut}}$](Jcut-definition.md)
- [P.10 — Vanishing-Coupling Witness](P.10-vanishing-coupling.md)
