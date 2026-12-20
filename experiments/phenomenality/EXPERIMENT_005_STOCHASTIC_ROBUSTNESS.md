# Experiment 005 — stochastic TPM robustness

**Status:** implementation committed; execution is pending the workflow run triggered by this commit.

Experiments 003 and 004 used deterministic TPMs and a common fixed point in each family. Their 2026 `phi_system` values were zero throughout. Experiment 005 addresses the state/fixed-point limitation by introducing controlled stochasticity.

## Design

- Three binary units, fixed complete directed off-diagonal wiring.
- The same 27 assignments of AND/OR/XOR rules to the three target units.
- Each deterministic gate output is passed through symmetric independent output noise:
  - `epsilon = 0.05`: logical 0 maps to P(1)=0.05; logical 1 maps to P(1)=0.95.
  - `epsilon = 0.15`: logical 0 maps to P(1)=0.15; logical 1 maps to P(1)=0.85.
- Every TPM entry is strictly between zero and one, so every binary state is reachable under every model.
- Common analyzed state: 011.
- Two IIT formalisms; 27 networks × 2 noise levels × 2 formalisms = 108 analyses.

The permutation group is computed against the complete stochastic TPM and fixed wiring, not merely the gate labels.

## Matching

B1 matches the rounded system `phi`, structure `big_phi`, distinction count, and relation count, while requiring different symmetry-group orders.

B2 requires equal symmetry-group order, different TPM fingerprints, and different rounded IIT summaries.

Matching is performed separately within each formalism and noise level. No cross-noise-level pairs are treated as matched.

## Why this matters

The deterministic fixed-point families yielded `phi_system = 0` for every model under the 2026 formalism. The stochastic family makes every state reachable and tests a non-fixed-point common state, allowing us to determine whether that outcome was a consequence of the earlier deterministic/state design.

## Limitations

This remains a three-node, binary, deliberately restricted family. The noise model is synthetic and is not a model of neural noise. The symmetry group is an exact TPM permutation automorphism group, not automatically a physical or gauge symmetry. IIT outputs are not independent measurements of phenomenal experience. B1 remains a summary-level match, not full CES identity.

Outputs: `results/matched_pairs_005.csv` and `results/matched_pairs_005.json`.
