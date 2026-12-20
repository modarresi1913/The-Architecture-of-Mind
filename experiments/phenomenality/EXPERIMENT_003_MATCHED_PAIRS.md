# Experiment 003 — three-node Boolean matched-pair search

**Status:** implementation committed; execution is pending a successful GitHub Actions run. No numerical findings are claimed yet.

## Question

Does the symmetry-group order of a complete interventional TPM provide information that is not already captured by a small IIT summary, and can systems with the same symmetry-group order have different IIT outputs?

This is a deliberately bounded computational probe. It does not test whether IIT or the symmetry hypothesis measures phenomenal experience.

## Design

- Three binary units, A/B/C.
- Fixed directed wiring: every unit receives the other two units; no self-inputs.
- Each target independently uses one of three deterministic Boolean update rules: AND, OR, XOR.
- Exhaustive family: (3^3 = 27) TPMs.
- The analyzed state is (0,0,0), a fixed point for every network in this family.
- Every TPM is analyzed under both `IIT_4_0_2023` and `IIT_4_0_2026`: 54 analyses.
- The transformation group is computed by testing all six node permutations against both the wiring matrix and every entry of the complete TPM.

The TPM is generated directly in PyPhi's documented little-endian state-by-node convention. The code uses the documented `pyphi.Substrate(tpm=..., cm=...)` and `pyphi.analyze(..., formalism=...)` interfaces.

## Pair-search definitions

**B1 — summary-matched, symmetry-different.** Two networks must have equal values after rounding `phi_system` and `big_phi_structure` to 10 decimal places, and equal distinction and relation counts, while having different symmetry-group orders.

This is *not* full cause-effect-structure identity. It is explicitly a match on the reported scalar/count summary only. A B1 hit would therefore motivate a stronger CES-level matching test, not settle it.

**B2 — same symmetry order, IIT-summary-different.** Two networks must have the same symmetry-group order, different TPM fingerprints, and different rounded IIT summaries.

Equal group order is weaker than equality of the full group action or representation. The complete group elements are nevertheless recorded in the per-network CSV for subsequent inspection.

## Outputs

The workflow writes:

- `results/matched_pairs_003.csv`: one row per network/formalism analysis.
- `results/matched_pairs_003.json`: all rows, matched pairs, method, and limitations.

The runner fails on non-finite IIT values or a mismatch between requested and returned formalism.

## Interpretation and limitations

1. The family has only three binary units and three selected logic rules; it is not representative of biological neural systems.
2. The state is fixed by construction, avoiding state-reachability mismatch across candidates.
3. The symmetry group is a permutation automorphism group of the full TPM plus wiring. It is not automatically a physical symmetry, gauge symmetry, or phenomenal symmetry.
4. PyPhi values are outputs internal to IIT's formalism, not independent observations of consciousness.
5. A positive B1 result is only a scalar/count-summary counterexample; a negative result only says this small family did not supply such a pair.
6. A positive B2 result shows that symmetry-group order alone does not determine the reported IIT summary within this family.

## Decision rule

- **Continue:** if B1 or B2 yields useful pairs, expand to larger, parameterized TPM families and test robustness under noise, node relabeling, and state changes.
- **Revise:** if group order is too coarse, compare the full permutation-group action, orbit structure, and invariant spectra.
- **Do not claim a bridge:** regardless of outcomes, no result here links the IIT summaries to E1, E2, or E3 without an independently justified psychophysical bridge and independent phenomenal ground truth.
