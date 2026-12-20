# Experiment 007 — Four-node stochastic ring and full symmetry-action matching

**Status:** executed successfully in GitHub Actions run [#25](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50582649428). Raw artifact: [pyphi-reference-results.zip](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50582649428/artifacts/17348765067). SHA-256: `be193120545f256ac92f31207c507db60b559529448fe143305304959c23c198`. Verified numerical findings are summarized below and in the [consolidated results report](PYPHI_IIT4_RESULTS.md#5-experiment-007--four-node-stochastic-ring-and-complete-group-action-comparison).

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


## Verified outcome

The successful run completed 42 analyses and 420 pairwise comparisons. All 21 manual group-order calculations agreed with PyPhi's `substrate_automorphisms()`.

| Measure | IIT 4.0 (2023) | IIT 4.0 (2026) |
|---|---:|---:|
| CES-isomorphic pairs | 0 / 210 | 0 / 210 |
| B1-full-action | 0 | 0 |
| B2-full-action | 48 | 48 |
| B2-order | 75 | 75 |
| Distinct group actions up to conjugacy | 5 | 5 |
| Distinct CES structure-signature hashes | 21 | 21 |

Group-order distribution: 1 (3 models), 2 (12), 4 (3), 8 (3). System `phi` ranged from 0 to 0.4137200850614982; structure `big_phi` ranged from 2.606525031801638 to 9.015463940276334 in both formalisms. All per-model `phi`, `big_phi`, and structure-signature hashes were identical between the two formalisms in this family.

The central result is B2-full-action: 48 pairs per formalism have the same complete TPM-preserving permutation-group action up to conjugacy but non-isomorphic PyPhi CES signatures. For example, AAAA and OOOO, and AAAA and XXXX, share the same group-action conjugacy class (order 8) but have different CES signatures.

B1 remains untested in a useful positive-pair sense: no pair among the 21 representatives was CES-isomorphic at the API's documented signature resolution. This absence must not be interpreted as evidence that B1 is impossible.

The result establishes insufficiency of this full group-action descriptor to determine PyPhi's tested CES signature in this finite family. It does not establish that the descriptor has no predictive value in other families, that the ring symmetries are physical, or that IIT signatures measure phenomenal experience.
