# ISRI — Intervention-Stable Recurrent Integration

## Stable identifier

`ISRI`

**Version:** 1.0.0
**Date:** 2026-12-07
**Status:** CONJECTURAL — not a consciousness measure

---

## Exact claim

A maximally closed subset $A$ of a finite stochastic physical network, satisfying the recurrent causal closure condition $C(A)$ (strong connectivity of the intervention-sensitive influence graph plus a strictly positive spectral gap for each admissible intervention) and an integration threshold $J(A) > \theta$, constitutes one phenomenal episode.

The ISRI identity hypothesis $H_{\mathrm{ISRI}}$ asserts that such a subset is identical to (or constitutes) a phenomenal episode. This is a candidate bridge, not a derived result.

---

## Research motivation

ISRI is the program's central operational physical descriptor. It developed historically under the labels ISRI, RIEI, $J_{\mathrm{cut}}$, and related terms. It is an attempt to specify a physical property that could serve as a candidate bridge to phenomenal experience, with the integration threshold $J_{\mathrm{cut}}$ as a computable measure.

---

## Formal definition

Let a finite stochastic physical network have state $X_t = (X_1^t, \ldots, X_n^t)$ and intervention kernels $K_u(x' | x)$ for a specified admissible intervention set $U$. For a subset $A$ of components:

- **Recurrent causal closure $C(A)$:** (i) the intervention-sensitive directed influence graph is strongly connected; (ii) for every $u \in U$, the restricted dynamics on $A$ admit a unique stationary distribution $\pi_u^A$ with a strictly positive spectral gap.
- **Directed cut influence $J_{\mathrm{cut}}(A; U)$:** the minimum over $u \in U$ and nonempty proper subsets $B \subset A$ of the minimum of the two directed cut sums.
- **ISRI identity hypothesis $H_{\mathrm{ISRI}}$:** a maximally closed subset $A$ satisfying $C(A)$ and $J_{\mathrm{cut}}(A; U) > \theta$ constitutes one phenomenal episode.

See [`../proofs-and-propositions/Jcut-definition.md`](../proofs-and-propositions/Jcut-definition.md) for the full formal definition.

---

## Assumptions

1. The system is finite-state with specified intervention kernels.
2. The intervention set $U$ is finite and preregistered.
3. The threshold $\theta$ is fixed independently of subjective reports.
4. The identity claim $H_{\mathrm{ISRI}}$ is a substantive psychophysical postulate, not a derivation.

---

## Explanatory target addressed

- **L2 (dynamics and causation):** addressed. $J_{\mathrm{cut}}$ is a well-defined physical measure.
- **E1 (presence):** NOT addressed. $C(A)$ and $J_{\mathrm{cut}} > \theta$ are physical conditions; their phenomenal significance requires the identity hypothesis, which is not independently warranted.
- **E2 (qualitative character):** NOT addressed. ISRI does not determine red vs. blue.
- **E3 / T4b (unity):** NOT addressed. Strong connectivity is causal mutual reachability, not derivation of a single subject.

---

## What ISRI explains

- A computable physical descriptor ($J_{\mathrm{cut}}$) with proven stability (Proposition P.14) and non-equivalence to stationary dependence and mixing (Proposition P.15).
- A candidate physical criterion for identifying integrated subsystems.
- A falsifiable physical prediction: if a controlled intervention destroys strong connectivity while preserving task performance, $C(A)$ becomes false.

---

## What ISRI does NOT explain

- Why an ISRI-qualifying subset is phenomenal (the identity hypothesis is a postulate).
- Why a particular quality (red vs. blue) attaches to a particular physical realization.
- Why one ISRI boundary is one subject (maximality is a physical criterion, not a phenomenal one).
- Why any physical episode is experienced at all.

---

## Independent motivation

- $J_{\mathrm{cut}}$ is computable from finite-state Markov kernels.
- $J_{\mathrm{cut}}$ has a perturbation bound (Proposition P.14): $|J_{\mathrm{cut}}(K) - J_{\mathrm{cut}}(\tilde K)| \leq 2|A|(|A|-1)\delta$.
- $J_{\mathrm{cut}}$ is not equivalent to stationary mutual information or spectral gap (Proposition P.15).
- $J_{\mathrm{cut}}$ detects one-step directed cross-coordinate sensitivity missed by contemporaneous stationary mutual information.

However, **none of this establishes that $J_{\mathrm{cut}}$ measures phenomenal integration**. The bridge from physical descriptor to experience is not independently warranted.

---

## Circularity audit

- Defining $J_{\mathrm{cut}}$ without phenomenal vocabulary: PASS.
- Defining the threshold $\theta$ without phenomenal vocabulary: PASS (if preregistered).
- Asserting $H_{\mathrm{ISRI}}$ (identity): FAIL — the identity is a postulate, not a derivation.
- Using report accuracy to calibrate $\theta$: RISK — substitutes T4a for E1.

---

## Countermodels

1. **Vanishing-coupling witness (Proposition P.10, corrected).** Strong connectivity and positive spectral gap do not imply a uniform positive lower bound on intercomponent causal influence. The audited symmetric noisy-copy kernel is specified in P.10: $p_1(x)=1/2+\varepsilon(2x_2-1)$ and $p_2(x)=1/2+\varepsilon(2x_1-1)$. It has strictly positive transitions, stationary distribution $(1/4-\varepsilon/2,1/4,1/4,1/4+\varepsilon/2)$, eigenvalues $1,0,4\varepsilon^2,-2\varepsilon$, and $J_{\mathrm{cut}}=2\varepsilon\to0$. The former absorbing-state family is retired.
2. **Feedforward functional duplicate.** A time-unrolled implementation may reproduce finite input-output trajectories while lacking recurrence.
3. **Disconnected copies.** Two independent qualifying networks satisfy $C$ individually but not jointly; ISRI's maximality clause predicts two candidates rather than one.
4. **Substrate replacement.** Electronic and biological implementations with matched intervention kernels both qualify if $C$ and $J$ are substrate-neutral.
5. **ISRI non-entailment (Proposition P.9).** For any nonempty physical model class admitting at least one system with $C(A)$ and $J(A) > \theta$, the purely physical ISRI conditions do not logically entail that $A$ is conscious.

---

## Falsification or failure conditions

- **Physical level:** $J_{\mathrm{cut}}$ fails to predict held-out report or perturbational outcomes beyond matched baselines.
- **Bridge level:** no independent phenomenal measurement validates the identity $E \equiv \mathrm{ISRI}$.
- **Countermodel survival:** the vanishing-coupling witness, inversion, and subject-overlap countermodels survive.

---

## Empirical or mathematical requirements

1. Fixed intervention family $U$.
2. Non-post-hoc graph threshold.
3. Computable $J$ and prespecified $\theta$.
4. Timescale and tie-breaking criterion for overlapping "maximally closed" subsets.
5. Preregistered physical predictions separate from phenomenal predictions.
6. Disclosed assumptions for measuring phenomenal states.

---

## Current evidence

- $J_{\mathrm{cut}}$ mathematics: PROVED-IN-FRAMEWORK (stability, non-equivalence).
- ISRI as a consciousness measure: NONE.
- Empirical validation: NONE (no participant-level neural data acquired).

---

## Epistemic status

**CONJECTURAL — not a consciousness measure.**

$J_{\mathrm{cut}}$ is a well-defined physical descriptor. The identity hypothesis $H_{\mathrm{ISRI}}$ is a conjectural bridge, not an established result.

---

## Unresolved explanatory debt

1. Independent warrant for the identity $E \equiv \mathrm{ISRI}$.
2. Phenomenal presence, red-blue specificity, and subject unity — all unproved.
3. Comparison against non-conscious controls and rival causal metrics.
4. Resolution of the vanishing-coupling, inversion, and subject-overlap countermodels.

---

## Revision history

- **v1.0.0 (2026-12-07):** initial record. Status CONJECTURAL. No revision yet.
- **Historical note:** The earlier vanishing-coupling family ($1-\varepsilon+\varepsilon x_2, 1-\varepsilon+\varepsilon x_1$) was RETIRED after audit (absorbing-state defect). The corrected family has $J_{\mathrm{cut}} = 2\varepsilon$.

---

## Related research records

- [`CDG-CBG.md`](CDG-CBG.md)
- [`RIEI.md`](RIEI.md)
- [`../proofs-and-propositions/Jcut-definition.md`](../proofs-and-propositions/Jcut-definition.md)
- [`../countermodels/isri-vanishing-coupling.md`](../countermodels/isri-vanishing-coupling.md)
- [`../countermodels/isri-subject-overlap.md`](../countermodels/isri-subject-overlap.md)
