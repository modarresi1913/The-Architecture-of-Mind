# Vanishing-Coupling Correction

## Stable identifier
`HIST-VC-CORRECTION`

## Status
**Earlier version RETIRED; audited replacement PROVED-IN-FRAMEWORK within the finite two-bit model.**

## Defect in the earlier family
The former transition probabilities
$$p_1=1-\varepsilon+\varepsilon x_2,\qquad p_2=1-\varepsilon+\varepsilon x_1$$
make state $11$ absorbing. The transition matrix is not strictly positive and the chain is not irreducible. Moreover, the current min-of-directed-cut-sums definition gives $J_{\mathrm{cut}}=\varepsilon$, not $2\varepsilon$. Any prior assertion of full-support transitions or irreducibility for that family is withdrawn.

## Adopted replacement
For $0<\varepsilon<1/2$, use
$$p_1(x)=\frac12+\varepsilon(2x_2-1),\qquad p_2(x)=\frac12+\varepsilon(2x_1-1),$$
with conditionally independent coordinate updates. In state order $(00,01,10,11)$ and $r=1/2-\varepsilon$, $s=1/2+\varepsilon$:
$$P_\varepsilon=\begin{pmatrix}r^2&rs&rs&s^2\\rs&r^2&s^2&rs\\rs&s^2&r^2&rs\\r^2&rs&rs&s^2\end{pmatrix}.$$
Its entries are positive; its stationary distribution is $(1/4-\varepsilon/2,1/4,1/4,1/4+\varepsilon/2)$; its eigenvalues are $1,0,4\varepsilon^2,-2\varepsilon$; and its absolute spectral gap is $1-2\varepsilon$. Both directed influences are $2\varepsilon$, hence $J_{\mathrm{cut}}=2\varepsilon\to0$.

## Verification
The adopted formula is checked by [the executable P.10 verifier](verify_p10_vanishing_coupling.py) and the [P.10 CI workflow](../../.github/workflows/p10-vanishing-coupling.yml). These checks verify the finite mathematical construction only; they do not validate ISRI as a theory of consciousness.

## Cross-references
- [P.10](P.10-vanishing-coupling.md)
- [Countermodel CM-ISRI-VC](../countermodels/isri-vanishing-coupling.md)
- [ISRI](../hypotheses/ISRI.md)
