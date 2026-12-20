# Experiment 007 — Four-node stochastic ring and full symmetry-action matching

**Status:** protocol and executable implementation committed; numerical findings are pending a successful GitHub Actions run. No result is claimed before the artifact is available.

## Question

Does comparing the complete TPM-preserving permutation-group action (rather than only its order) expose matched cases that were invisible in the three-node families? Specifically:

- **B1-full-action:** PyPhi CES signatures are isomorphic up to node relabeling, while the full TPM symmetry groups are not conjugate as permutation groups.
- **B2-full-action:** the full TPM symmetry groups are conjugate (same action up to relabeling), while PyPhi CES signatures are non-isomorphic.

A secondary B2 count records equal group order with non-isomorphic CES signatures. This deliberately weaker criterion is reported separately.

## Model family

- Four binary nodes on an undirected four-cycle.
- Each node updates from its two ring neighbors using one of AND, OR, XOR.
- All (3^4=81) assignments are reduced to canonical representatives under the ring's dihedral relabelings. This yields 21 representatives; the script asserts this count.
- Independent symmetric output noise: (epsilon=0.10), so logical 0 maps to (P(1)=0.10), and logical 1 maps to (P(1)=0.90).
- Common analyzed state: 0101. Since every TPM entry is strictly between zero and one, all 16 states are reachable.
- Both IIT 4.0 formalisms are analyzed independently: 2023 and 2026.

The ring and local gate family are controlled mathematical test systems, not empirically identified neural circuits.

## Group-action descriptor

For every model, enumerate all 24 node permutations and retain exactly those preserving both the connectivity matrix and every entry of the stochastic TPM under the corresponding state/node relabeling. Cross-check the resulting group order against PyPhi's `substrate_automorphisms()`.

The comparison descriptor is the complete permutation group, canonicalized under conjugation by all 24 node permutations. This avoids treating two differently labeled copies of the same group action as distinct. The exact canonical encoding and its SHA-256 are retained in the raw rows.

## CES comparison

For each formalism, compare every unordered pair of the 21 representatives with PyPhi's documented `are_structures_isomorphic()` function. The run therefore performs 42 analyses and 420 pairwise CES comparisons if the asserted family size is met.

The tested CES resolution is PyPhi's documented `structure_signature`; it is not an unrestricted comparison of full repertoires and partitions. The protocol does not silently upgrade that API's scope.

## Predeclared matching rules

- B1-full-action: CES isomorphic and conjugacy-canonical full group-action hashes differ.
- B2-full-action: conjugacy-canonical full group-action hashes match and CES is non-isomorphic.
- B2-order (secondary): group orders match and CES is non-isomorphic.

No tolerance is applied to the permutation-group identity: the group is enumerated from the complete TPM using exact equality of the represented floating-point entries. The fixed noise value is represented identically across all models.

## Outputs and fail-fast checks

The workflow writes:
- `experiment_007_four_node_rows.csv`
- `experiment_007_four_node_pairs.csv`
- `experiment_007_four_node_results.json`

It aborts if the dihedral orbit count, analysis count, pair count, formalism identity, finite IIT values, or manual/PyPhi automorphism-order cross-check fails.

## Interpretation constraints

A positive B1 or B2 result is a statement about this finite mathematical family and PyPhi's documented CES signature. It is not evidence that abstract graph automorphisms are physical/gauge symmetries, nor that IIT quantities track phenomenal experience. A negative result is bounded by the chosen topology, gate family, noise level, state, and CES-signature definition. None of these computations measures E1, E2, or E3, and none solves the hard problem.
