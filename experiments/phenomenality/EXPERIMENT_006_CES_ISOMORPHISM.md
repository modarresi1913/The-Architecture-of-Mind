# Experiment 006 — PyPhi cause-effect-structure isomorphism

**Status:** implementation committed; execution is pending the workflow run triggered by this commit.

Experiments 003–005 compared IIT scalar/count summaries. That is not enough to establish that two systems have the same IIT cause-effect structure. Experiment 006 uses PyPhi's documented `are_structures_isomorphic()` function to compare the structures up to a bijection of node indices.

## Design

- Same 27 deterministic AND/OR/XOR networks as Experiment 003.
- Three binary units, fixed complete directed off-diagonal wiring.
- Common state 000.
- Both IIT 4.0 formalisms.
- 54 PyPhi analyses.
- 27 choose 2 = 351 pair checks per formalism; 702 total.
- For each model, record the exact TPM-preserving permutation group and a hash of the PyPhi `structure_signature`.

## Pair definitions

**B1-CES:** PyPhi reports two cause-effect structures isomorphic up to node relabeling, but the complete TPM automorphism groups have different orders.

**B2-CES:** Two systems have the same TPM automorphism-group order, but their PyPhi cause-effect structures are non-isomorphic under the same API.

These are stronger than Experiment 003's summary-only matches. They still do not establish identity of every causal object: PyPhi documents that `structure_signature` includes distinction mechanisms, mechanism states, cause/effect purviews and specified states, distinction φ values, relation membership and relation φ values, but excludes full repertoires and partitions. The test is therefore a signature-level CES isomorphism, not an unrestricted identity theorem.

## Interpretation

- A B1-CES hit would show that this TPM symmetry descriptor distinguishes systems whose PyPhi structures are equivalent at the documented signature resolution.
- A B2-CES hit would show that group order is too coarse even to determine the signature-level IIT structure.
- No B1-CES hit does not prove that the structures determine the symmetry group; it only reports no such pair in this finite family.

The group is a permutation automorphism group of a TPM and wiring matrix. It is not automatically a physical or gauge symmetry. PyPhi structure outputs are not independent phenomenal measurements.

Outputs: `results/experiment_006_ces_rows.csv`, `results/experiment_006_ces_pairs.csv`, and `results/experiment_006_ces_isomorphism.json`.


The custom TPM permutation-group count is also cross-checked against PyPhi's `substrate_automorphisms()`; any disagreement fails the run. This independently validates the symmetry-group counting implementation against PyPhi's behavior-aware substrate automorphism routine.
