# PyPhi IIT 4.0 benchmark — verified computational results

**Execution:** GitHub Actions run [#14](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50580591844)  
**Run commit:** `27437d92604f22a20005a675855f1bf73ac9e99d`  
**Artifact:** [pyphi-reference-results.zip](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50580275051/artifacts/17346984125)  
**Artifact SHA-256:** `7cf98392ef3e606e95577d4d50bdaec41135830043ca88785464782557b5d10e`  
**Environment:** Python 3.13.18; PyPhi 2.0.0rc4; NumPy 2.5.5. Full package freeze: [environment.lock.txt](../../benchmarks/pyphi-reference/environment.lock.txt).  
**Result:** all benchmark steps completed successfully; the exact Python 3.13.18 and package lock was verified; CSV and JSON outputs were uploaded.

## 1. Reference substrate: formalism-version comparison

The documented PyPhi example `pyphi.examples.iit4_2023_fig1a_substrate()` was analyzed with the same state `(0,1,1)` and subset `(0,1)`.

| Quantity | IIT 4.0 (2023) | IIT 4.0 (2026) |
|---|---:|---:|
| System integrated information, φₛ | 0.1718628889918045 | 0.04049680811800574 |
| Structure integrated information, Φ | 1.56268646990457 | 1.56268646990457 |
| Distinctions | 3 | 3 |
| Relations | 7 | 7 |

**Interpretation:** on this fixed example, the formalism update changes φₛ but not the reported Φ-structure summary. These are distinct IIT quantities and must not be conflated. This is a software/reference reproduction, not an independent measurement of experience.

## 2. Deterministic matched-pair families

| Experiment | Gate family | Common state | Networks | Analyses | B1 hits | B2 hits |
|---|---|---:|---:|---:|---:|---:|
| 003 | AND / OR / XOR | 000 | 27 | 54 | 0 | 276 |
| 004 | AND / OR / XNOR | 111 | 27 | 54 | 0 | 276 |

B1 means equality of the declared rounded IIT summary (φₛ, Φ, distinction count, relation count) with different symmetry-group orders. B2 means equal symmetry-group order but different TPM fingerprints and different IIT summaries. Counts include both formalisms; each B2 count splits evenly into 138 pairs per formalism.

For both families, the symmetry-group order distribution was:

| Group order | Networks |
|---:|---:|
| 1 | 6 |
| 2 | 18 |
| 6 | 3 |

In both deterministic families, IIT 4.0 (2026) returned φₛ = 0 for all 27 models. IIT 4.0 (2023) ranged from 0 to 6.0. The structure Φ ranged from 1.6601499971 to 40.3333333333 in both formalisms.

**Representative B2 counterexample — Experiment 003, IIT 4.0 (2023):**

- `AAO` (AND, AND, OR): symmetry order 2; φₛ = 0; Φ = 4.6484199919; 4 distinctions; 10 relations.
- `AAX` (AND, AND, XOR): symmetry order 2; φₛ = 0; Φ = 4.8202999942; 4 distinctions; 11 relations.

The two systems have the same symmetry-group order but different TPMs and different IIT summaries. Thus **symmetry-group order alone is not sufficient to determine the reported IIT summary** in this model family.

Experiment 004 repeats the search at a different common fixed point and with XNOR replacing XOR. It yields the same qualitative B1/B2 counts. This reduces the likelihood that the B2 finding is an artifact of only one of the two deterministic gate/state choices. It does not remove the broader small-family limitation.

## 3. Stochastic robustness: Experiment 005

The third family applies independent symmetric output noise to each gate:

- `epsilon = 0.05`: logical 0 → P(1)=0.05; logical 1 → P(1)=0.95.
- `epsilon = 0.15`: logical 0 → P(1)=0.15; logical 1 → P(1)=0.85.

All TPM entries are strictly between zero and one; therefore all eight states are reachable. The shared analyzed state was 011.

- 27 networks at each of two noise levels.
- 2 IIT formalisms.
- 108 analyses in total.
- B1 hits: 0.
- B2 hits: 640 total, or 160 within each formalism × noise-level cell.

**System φₛ ranges:**

| Formalism | Noise | Minimum φₛ | Maximum φₛ |
|---|---:|---:|---:|
| 2023 | 0.05 | 0 | 1.3775513328 |
| 2023 | 0.15 | 0 | 1.0501876979 |
| 2026 | 0.05 | 0 | 0.2220017443 |
| 2026 | 0.15 | 0 | 0.7033957609 |

The 2026 formalism now yields nonzero φₛ for some models. Therefore the all-zero φₛ result in Experiments 003–004 was specific to those deterministic model/state families, not a universal result for this three-node architecture.

Across the same 27 gate assignments when noise changed from 0.05 to 0.15:
- Mean absolute φₛ change: 0.1034673437 (2023), 0.0810303378 (2026).
- Mean absolute Φ change: 0.8361805108 in both formalisms.
- φₛ changed for 14/27 gate assignments; Φ changed for 24/27.

This establishes sensitivity of IIT outputs to the specified stochastic dynamics in this toy family. It does not establish a relation between those values and phenomenal properties.

## 4. What the results do and do not establish

### Supported

1. The reference PyPhi example runs under both named formalisms in a pinned environment.
2. The 2023 and 2026 formalisms can produce different φₛ values on an identical substrate/state/subset.
3. In the tested deterministic and stochastic families, equal symmetry-group order can coexist with different TPMs and different IIT summary outputs.
4. Adding controlled output noise changes IIT quantities for many, but not all, gate assignments.

### Not supported

1. No B1 match was found under the chosen summary-level criterion. This does not prove that no such pair exists outside these finite families.
2. B1 tests only rounded scalar/count summaries, not identity of the complete cause-effect structure (CES).
3. B2 uses equality of group order, not equality of the full permutation group action, orbit structure, or a physically justified symmetry representation.
4. The graph/TPM automorphism group is not automatically a physical symmetry or gauge symmetry.
5. The benchmark contains no independent phenomenal ground truth and measures none of E1, E2, or E3.
6. No result validates H-SYM as a theory of consciousness or solves the hard problem.

## 5. Next decisive test

The next stage must move beyond group order and small Boolean gates:

1. Compare full TPM-preserving group actions, not only their cardinalities.
2. Search for B1 pairs using stronger, predeclared equivalence criteria over the complete IIT CES, including distinctions and relations.
3. Expand to larger and parameterized stochastic TPMs, with explicit controls for state, grain, intervention algebra, and noise.
4. Test whether a physically justified symmetry descriptor adds out-of-sample predictive value beyond full causal structure and IIT descriptors.
5. Only then derive a separate empirical prediction for E1/E2/E3. No IIT statistic may be relabeled as phenomenal ground truth.

**Current conclusion:** the simplest symmetry descriptor (group order) is too coarse to determine even the tested IIT summary outputs. The richer symmetry–causality hypothesis remains open and unvalidated. The hard problem remains unresolved.


## 6. Structure-level isomorphism: Experiment 006

The final workflow run also executed 702 pairwise comparisons using PyPhi's `are_structures_isomorphic()` API, which compares cause-effect structures up to a bijection of node indices at the documented `structure_signature` resolution.

| Measure | IIT 4.0 (2023) | IIT 4.0 (2026) |
|---|---:|---:|
| Pairwise comparisons | 351 | 351 |
| Isomorphic structure pairs | 30 | 30 |
| B1-CES: isomorphic structures, different TPM symmetry-group order | 0 | 0 |
| B2-CES: same TPM symmetry-group order, non-isomorphic structures | 141 | 141 |
| Same scalar/count summary pairs | 33 | 33 |
| Same summary but non-isomorphic structures | 3 | 3 |

The 30 isomorphic pairs in each formalism split into 15 pairs with symmetry order 1 and 15 pairs with symmetry order 2. None had different symmetry-group orders.

**Three pairs had identical scalar/count summaries but non-isomorphic PyPhi structure signatures in both formalisms:**
- `AAO` vs. `AOA`
- `AAO` vs. `OAA`
- `AOA` vs. `OAA`

Each had symmetry-group order 2. This directly shows that the scalar/count summary used in Experiments 003–005 is insufficient to identify even the documented PyPhi structure signature.

**Cross-check:** for all 27 networks, the custom TPM-permutation group count exactly matched PyPhi's built-in `substrate_automorphisms()` count. The workflow fails if any model disagrees.

### Scope of the structure comparison

PyPhi documents that `structure_signature` includes distinction mechanisms, mechanism states, cause/effect purviews and specified states, distinction φ values, relation membership and relation φ values. It does **not** include full repertoires or partitions; when relations are analytical rather than enumerable, relation aggregates stand in for per-relation records. Thus Experiment 006 is stronger than scalar/count matching, but it is not unrestricted identity of every causal object. See the [PyPhi automorphism API](https://pyphi.readthedocs.io/en/latest/reference/_autosummary/pyphi.automorphism.html).

### Updated interpretation

The finite family now supports a sharper conclusion: symmetry-group order is too coarse to determine the tested IIT structure signature, and scalar/count summaries are too coarse to identify that signature. However, this family produced no pair of isomorphic PyPhi structures with different TPM symmetry-group orders. That is a bounded negative result, not a proof that a richer symmetry descriptor is redundant or that no B1-CES pair exists in other model families.

No experiment here measures E1, E2, or E3. The hard problem remains unresolved.
