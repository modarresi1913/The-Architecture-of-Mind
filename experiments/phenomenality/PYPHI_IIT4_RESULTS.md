# PyPhi IIT 4.0 benchmark — verified computational results

**Latest complete execution:** GitHub Actions run [#25](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50582649428)  
**Run commit:** `da97b041d8f568439d977879d22e1b03b9f0d3bb`  
**Artifact:** [pyphi-reference-results.zip](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50582649428/artifacts/17348765067)  
**Artifact SHA-256:** `be193120545f256ac92f31207c507db60b559529448fe143305304959c23c198`  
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

## 5. Experiment 007 — four-node stochastic ring and complete group-action comparison

**Execution:** GitHub Actions run [#25](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50582649428)  
**Run commit:** `da97b041d8f568439d977879d22e1b03b9f0d3bb`  
**Artifact:** [pyphi-reference-results.zip](https://github.com/modarresi1913/The-Architecture-of-Mind/actions/runs/50582649428/artifacts/17348765067)  
**Artifact SHA-256:** `be193120545f256ac92f31207c507db60b559529448fe143305304959c23c198`  
**Execution status:** success; all 14 workflow steps completed, including the Experiment 007 script, pinned environment verification, and artifact upload.

### Design

- Four binary nodes on an undirected four-cycle; each node receives its two ring-neighbor states.
- All 81 assignments of AND/OR/XOR update gates reduced to 21 representatives under the ring's dihedral relabelings.
- Independent symmetric output noise `epsilon=0.10`; all 16 states reachable.
- Common state `0101`.
- Both IIT 4.0 formalisms.
- 42 analyses and 420 pairwise PyPhi CES isomorphism checks.
- For every model, all 24 node permutations were tested against both the full connectivity matrix and every stochastic TPM entry. The resulting group order was cross-checked against PyPhi's `substrate_automorphisms()`; the workflow passed all 21 cross-checks.

### Results

| Measure | IIT 4.0 (2023) | IIT 4.0 (2026) |
|---|---:|---:|
| Models | 21 | 21 |
| Pairwise CES comparisons | 210 | 210 |
| CES-isomorphic pairs | 0 | 0 |
| B1-full-action: CES-isomorphic, different full group actions | 0 | 0 |
| B2-full-action: same full group action, non-isomorphic CES | 48 | 48 |
| B2-order: same group order, non-isomorphic CES | 75 | 75 |
| Distinct complete group actions up to conjugacy | 5 | 5 |
| Distinct PyPhi structure-signature hashes | 21 | 21 |

Group-order distribution across the 21 representatives:

| Group order | Models |
|---:|---:|
| 1 | 3 |
| 2 | 12 |
| 4 | 3 |
| 8 | 3 |

The full-action B2 result is not merely an order collision. It includes different TPMs with the same complete permutation-group action up to conjugacy but non-isomorphic PyPhi CES signatures. For example, `AAAA` (all AND) versus `OOOO` (all OR), and `AAAA` versus `XXXX` (all XOR), both have group order 8 and the same conjugacy class of the full TPM-preserving permutation group, but their PyPhi CES signatures are non-isomorphic.

**B1-full-action was not found.** More strongly, no pair among these 21 representatives was classified as CES-isomorphic by the documented PyPhi API. This means the negative B1 result is partly a consequence of this family having no positive CES-isomorphism pairs at all; it is not evidence that the full symmetry action predicts or uniquely determines CES identity.

For both formalisms, system `phi` ranged from 0 to 0.4137200850614982, and structure `big_phi` ranged from 2.606525031801638 to 9.015463940276334. Distinction counts ranged from 2 to 6; relation counts ranged from 2 to 14. All 21 per-model outputs (system phi, structure big_phi, and structure-signature hash) were identical across the two named formalisms in this particular family. This empirical equality is family-specific; it does not erase the formal distinction between the 2023 and 2026 definitions or contradict their different outputs on the reference example.

### Interpretation

Experiment 007 establishes, within this finite stochastic ring family and at PyPhi's documented structure-signature resolution, that **even the complete TPM-preserving permutation-group action up to conjugacy is insufficient to determine the tested CES signature**: 48 pairs per formalism share the same full group action but have non-isomorphic CES signatures.

It does **not** establish that the group action is physically meaningful, that it predicts phenomenal structure, or that a richer symmetry descriptor cannot add predictive value. The ring is an abstract stipulated topology, not a measured physical system. PyPhi's structure signature still omits full repertoires and partitions. The zero-isomorphism result also means B1 remains untested in a useful positive-pair sense.

### Updated conclusion

The hierarchy of tested descriptors is now clearer:

1. Group order is too coarse.
2. The complete TPM-preserving permutation-group action up to conjugacy is also too coarse to determine the tested PyPhi CES signature in this family.
3. This does not show that all symmetry information is redundant: no physically justified transformation group or out-of-sample predictive test has yet been supplied.
4. None of these computations measures E1, E2, or E3. The hard problem remains unresolved.

## 6. Next decisive test

The next experiment should not simply enlarge the node count while repeating the same Boolean-ring construction. It should address the current identification bottleneck:

1. Construct model pairs with a positive chance of CES isomorphism, then search for B1-full-action pairs under the same complete group-action comparison.
2. Compare the full causal objects beyond `structure_signature`, especially repertoires and partitions, or explicitly label the current API-resolution limitation.
3. Introduce physically motivated, independently specified transformation groups rather than treating graph automorphisms as physical symmetries.
4. Use matched causal controls and out-of-sample prediction to test whether a symmetry descriptor adds information beyond the complete causal model.
5. Derive separate falsifiable predictions for E1/E2/E3 only after a non-circular bridge principle is specified.

The richer symmetry–causality hypothesis remains open and unvalidated. The hard problem remains unresolved.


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
