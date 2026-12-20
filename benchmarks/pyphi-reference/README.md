# PyPhi reference benchmark — execution record

**Purpose:** establish a reproducible IIT computational baseline before matched-system comparisons.  
**Status:** implementation committed; execution is delegated to GitHub Actions. No numerical result is claimed until the workflow artifact exists.

## Fixed benchmark

- PyPhi example: `pyphi.examples.iit4_2023_fig1a_substrate()`
- State: `(0, 1, 1)`
- Candidate subset: `(0, 1)`
- Formalisms: `IIT_4_0_2023` and `IIT_4_0_2026`
- Outputs recorded separately: system integrated information `phi`, structure integrated information `big_phi`, number of distinctions, number of relations, PyPhi version.
- Structural descriptor: automorphism count of the example's documented three-unit connectivity matrix. The matrix and convention are stored in the script.

The two formalism runs use the same substrate, state, and subset. This isolates formalism-version effects; it does not isolate a causal effect of symmetry.

## Why this baseline matters

PyPhi documentation distinguishes the 2023 IIT 4.0 formalism from its 2026 update. The two can produce different values on the same system. The benchmark must not silently pool them or label a 2026 result as a 2023 result.

The documented example is intentionally small and tractable. It is a software/reference check, not a representative sample of brains, not a test of E1/E2/E3, and not an independent validation of IIT's psychophysical postulates.

## Reproduction

The GitHub Actions workflow installs PyPhi 2.x (release candidate or later compatible version), records the resolved version, executes:

```bash
python benchmarks/pyphi-reference/run_reference.py
```

It uploads CSV and JSON outputs as the `pyphi-reference-results` artifact.

## Acceptance checks

- Both formalism labels must be present in the output.
- Both rows must share the same state, subset, and PyPhi version.
- All numeric outputs must be finite.
- The artifact must be attached to a successful workflow run before any result is quoted in a report.

## Next stage

Only after this baseline executes successfully should the project construct a small TPM family and search for matched pairs under explicit tolerances. Candidate symmetry descriptors must be computed from a physically justified transformation group, not automatically equated with graph automorphism. The next stage must compare full causal models and report all search constraints and failed matches.


## Additional matched-pair searches

The workflow now runs three complementary families after the reference example:

- `experiment_003_matched_pairs.py`: 27 deterministic AND/OR/XOR TPMs at common fixed state 000; 54 IIT analyses.
- `experiment_004_nonzero_state.py`: 27 deterministic AND/OR/XNOR TPMs at common fixed state 111; 54 IIT analyses.
- `experiment_005_stochastic_robustness.py`: 27 AND/OR/XOR networks at each of two symmetric output-noise levels (0.05 and 0.15), analyzed at shared reachable state 011; 108 IIT analyses.

Each family computes the full TPM-preserving permutation group and searches B1/B2 pairs separately within each formalism (and noise level for Experiment 005). The exact Python/package lock is checked before artifacts are uploaded.

Protocols:
- [Experiment 003](../../experiments/phenomenality/EXPERIMENT_003_MATCHED_PAIRS.md)
- [Experiment 004](../../experiments/phenomenality/EXPERIMENT_004_NONZERO_STATE.md)
- [Experiment 005](../../experiments/phenomenality/EXPERIMENT_005_STOCHASTIC_ROBUSTNESS.md)

These are finite computational probes. They do not measure phenomenal experience or establish a physical-to-phenomenal bridge.


## Experiment 006 — structure-level matching

The workflow also runs `experiment_006_ces_isomorphism.py`, which compares every pair in the deterministic 27-network family under both IIT 4.0 formalisms using PyPhi's `are_structures_isomorphic()` API. This tests B1-CES (isomorphic structures, different TPM symmetry-group orders) and B2-CES (same symmetry order, non-isomorphic structures), a stronger comparison than the scalar/count summaries in Experiments 003–005.

The documented `structure_signature` omits full repertoires and partitions, so this is not unrestricted identity of all causal objects. See [Experiment 006 protocol](../../experiments/phenomenality/EXPERIMENT_006_CES_ISOMORPHISM.md).


## Experiment 007 — four-node stochastic ring

The next stage moves beyond three nodes. It exhausts the 81 assignments of AND/OR/XOR update rules on a four-node ring up to dihedral relabeling (21 representatives), applies symmetric output noise `epsilon=0.10`, and analyzes the common reachable state `0101` under both IIT 4.0 formalisms.

Unlike Experiment 006, the primary descriptor is the **complete TPM-preserving permutation-group action up to conjugacy**, not merely its order. It searches:
- B1-full-action: isomorphic PyPhi CES signatures but different complete group actions.
- B2-full-action: identical complete group actions up to relabeling but non-isomorphic CES signatures.
- B2-order as a separately reported, weaker control.

The script cross-checks each group order against PyPhi's `substrate_automorphisms()`, then performs 42 analyses and 420 pairwise CES comparisons if all assertions pass. The verified outcome is recorded in the [consolidated results report](../../experiments/phenomenality/PYPHI_IIT4_RESULTS.md#5-experiment-007--four-node-stochastic-ring-and-complete-group-action-comparison); raw CSV/JSON files are preserved in [successful run #25](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50582649428), artifact [17348765067](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50582649428/artifacts/17348765067).

Protocol: [Experiment 007](../../experiments/phenomenality/EXPERIMENT_007_FOUR_NODE_STOCHASTIC_RING.md).

As before, this is a finite abstract model family. The ring automorphisms are not thereby physical symmetries, and PyPhi CES signatures are not phenomenal measurements.


**Verified result:** 42 analyses and 420 pairwise comparisons completed successfully. B1-full-action = 0 and B2-full-action = 48 in each formalism; B2-order = 75 in each formalism. No pair among the 21 representatives was CES-isomorphic at the tested API resolution. The complete result, limitations, and artifact hash are in the consolidated report.
