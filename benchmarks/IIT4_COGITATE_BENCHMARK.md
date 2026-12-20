# Benchmark: The Architecture of Mind vs. IIT 4.0 and COGITATE

**Status:** theory-level benchmark specification; not yet a numerical comparison against PyPhi and not a reanalysis of COGITATE data.  
**Date:** 2026-12-19  
**Scope:** compare the current symmetry–causality research track with (i) IIT 4.0 as formalized in its primary paper and implemented by PyPhi 2.0, and (ii) the empirical predictions tested by the COGITATE adversarial collaboration.

## Executive finding

The current experiments do **not** establish a novel theory of consciousness and do not yet distinguish the project's proposal from IIT or other causal-structural approaches.

- Experiment 001 found that graph automorphism-group size alone is not a sufficient statistic for the simulator's intervention-response distinguishability.
- Experiment 002 found numerical invariance of the full-basis response-distance statistic under node relabeling, while showing substantial sensitivity to the intervention basis.
- Neither experiment computes IIT 4.0 quantities, measures phenomenal properties, or tests a psychophysical bridge principle.

The next defensible goal is therefore not to claim that symmetry explains experience. It is to construct controlled counterexamples and matched systems that test whether a carefully defined symmetry–causality descriptor adds predictive information beyond established causal and neural baselines.

## 1. Reference frameworks

### 1.1 IIT 4.0

IIT 4.0 starts from five proposed axioms of phenomenal existence:

1. Intrinsicality — experience exists for itself.
2. Information — experience is specific.
3. Integration — experience is unitary and irreducible.
4. Exclusion — experience is definite.
5. Composition — experience has structured distinctions and relations.

It maps these to physical postulates formulated in terms of intrinsic cause–effect power. The framework includes more than a scalar integration score: its explanatory target is the system's maximally irreducible cause–effect structure, including distinctions and relations.

**Benchmark implication:** comparing a graph automorphism count or a generic response-distance statistic with a single reported Φ value would be an inadequate test of IIT 4.0. The comparison must preserve the state, transition probabilities, candidate system, temporal grain, and relevant IIT 4.0 cause–effect structure. Where computationally feasible, use PyPhi 2.0 rather than treating an older IIT 3.0 implementation as equivalent.

**Implementation caution:** PyPhi's repository describes its 2.0 line as the IIT 4.0 implementation and documents it as a release candidate in the retrieved README. The same README says the current PyPI stable release remains 1.2 (IIT 3.0), while 2.0 requires Python 3.13+. Any computational report must pin the exact package version/commit and configuration. Do not write “IIT 4.0 computed” if the run used PyPhi 1.2.

### 1.2 COGITATE

The 2025 Nature adversarial collaboration tested preregistered, divergent predictions from IIT and global neuronal workspace theory (GNWT) in 256 participants, using fMRI, MEG, and intracranial EEG. The study focused on three empirical domains:

- where conscious content can be decoded (posterior cortex versus prefrontal cortex);
- how neural activity relates to the duration and maintenance of conscious percepts;
- patterns of connectivity predicted by the competing accounts.

The results supported some predictions while challenging important claims of both theories. For IIT, the reported absence of sustained synchronization within posterior cortex challenged a central tested prediction. For GNWT, the general lack of ignition at stimulus offset and limited representation of some conscious dimensions in prefrontal cortex were challenges. The authors also emphasize that the study did not exhaust the full phenomenal richness of experience.

**Benchmark implication:** COGITATE is an empirical benchmark for specified neural predictions, not an experimental solution to the hard problem. It cannot validate or falsify an abstract symmetry–phenomenality bridge unless that proposal first derives distinct neural predictions and measurement procedures.

## 2. What the current project actually contributes

| Dimension | Current status | What it does not establish |
|---|---|---|
| Structural symmetry | Exhaustive enumeration of 64 directed, loop-free three-node graphs | A physical symmetry principle; graph automorphism is not automatically a physical or gauge symmetry |
| Intervention-response profile | Simulator-defined Hamming response-distance | Intrinsic causal power in the IIT 4.0 sense |
| Relabeling invariance | Full-basis statistic invariant to numerical precision in the tested finite model | Phenomenal invariance or a psychophysical law |
| Intervention accessibility | Single-node intervention choice changes the statistic | Which intervention algebra is physically privileged |
| Phenomenal mapping | No independently measured phenomenal variable | E1, E2, or E3; necessity or sufficiency for experience |

The project's current mathematical object is best described as a **candidate structural descriptor**, not a consciousness measure:

\[
\mathcal{S}=(X,T,G,\Gamma)
\]

where \(X\) is the state space, \(T\) the transition dynamics, \(G\) a specified transformation group, and \(\Gamma\) the intervention/causal structure.

A critical distinction must be maintained: graph automorphisms preserve a chosen graph representation. They are not automatically symmetries of the underlying physical system. The physical interpretation of \(G\), its action on states, and its relation to interventions must be justified independently.

## 3. Competing hypotheses to benchmark

The following are comparison targets, not claims that the project has already derived them.

- **H-IIT:** the relevant system's phenomenal properties are determined by its intrinsic, maximally irreducible cause–effect structure as specified by IIT 4.0.
- **H-GNWT:** the relevant conscious contents depend on the global availability/broadcasting dynamics and their neural implementation.
- **H-SYM (candidate):** a physically justified symmetry–causality structure contains explanatory or predictive information not captured by the selected IIT 4.0 and GNWT descriptors.
- **H-NULL:** after controlling for transition dynamics, intervention structure, and established descriptors, the proposed symmetry variables add no robust explanatory or predictive value.

H-SYM is not yet a complete theory. It has no established mapping from a physical descriptor to E1 (presence), E2 (qualitative character), or E3 (subject unity/perspective). A result that predicts only response distinguishability is not a result about phenomenal experience.

## 4. The decisive computational benchmark

### Stage A — exact baseline and reproducibility

1. Pin a specific PyPhi 2.0 release candidate or commit, Python version, and all configuration choices.
2. Select a tractable set of small, fully specified transition-probability matrices (TPMs), including deterministic and stochastic systems.
3. For each system, preserve the complete TPM, state, candidate subsystem, temporal grain, and PyPhi output.
4. Compute the project's response-profile descriptors from the same underlying systems, with intervention sets and horizons explicitly declared.
5. Store raw inputs, software versions, outputs, and hashes. Do not compare values computed under different grains or different system boundaries as if they were matched.

**Pass condition:** another researcher can reproduce both the IIT baseline and the candidate descriptors from the stored inputs.

### Stage B — matched counterexamples

Construct two complementary families:

**B1. Match IIT-relevant structure as closely as possible; vary candidate symmetry structure.**  
Search for pairs of systems whose IIT 4.0 cause–effect structures and relevant quantitative outputs are equivalent or tightly matched under a predeclared tolerance, while the proposed symmetry descriptor differs. Test whether the descriptor predicts a further independently defined physical or behavioral outcome.

**B2. Match candidate symmetry structure; vary causal organization.**  
Search for systems with the same proposed symmetry descriptor but different intervention-response profiles and IIT 4.0 structures. This tests whether the candidate descriptor is too coarse to carry the explanatory burden.

For each pair, report the exact equivalence criterion, tolerance, search procedure, failed searches, and all selected pairs. Do not select only examples that favor H-SYM.

**Important:** these are tests of whether the descriptor adds structural information. They do not, by themselves, establish that the difference is phenomenal.

### Stage C — robustness controls

Repeat the analysis across:

- node relabelings and alternative but physically equivalent encodings;
- justified intervention bases, including full and restricted access;
- temporal horizons and temporal grains;
- deterministic and stochastic transition rules;
- weighted and unweighted networks;
- small changes in parameters and measurement noise.

A candidate that changes under arbitrary relabeling is defective. A candidate that changes under a physically meaningful change of intervention access may still be legitimate, but the theory must explain why that access is physically privileged.

### Stage D — empirical bridge to COGITATE-style tests

Before using human neural data, derive at least one preregisterable prediction that differs from IIT and GNWT. It must specify:

1. the physical/neural variable to be measured;
2. the manipulation or contrast;
3. the expected direction or distribution under H-SYM, H-IIT, and H-GNWT;
4. the outcome that would count against H-SYM;
5. controls for attention, task demands, report, stimulus properties, and measurement sensitivity.

A statement such as “symmetry matters for consciousness” is not a prediction. A prediction must identify a measurable contrast for which the competing frameworks disagree.

## 5. Current verdict

| Question | Verdict |
|---|---|
| Does automorphism-group size alone explain intervention-response distinguishability? | Not in the tested model class. |
| Is the current response-distance invariant under node relabeling with the full intervention basis? | Yes, to numerical precision in Experiment 002. |
| Has the project shown an advantage over IIT 4.0? | No. IIT 4.0 has not yet been computed on matched systems. |
| Has the project generated a distinct COGITATE-style neural prediction? | No. |
| Has a physical-to-phenomenal bridge been established? | No. |
| Is the symmetry–causality direction worth further testing? | Yes, as a constrained candidate research program, not as an established theory. |

The most important negative result is methodological: **the current evidence does not justify treating symmetry breaking, residual automorphism, or response distinguishability as a proxy for phenomenal structure.**

## 6. Decision rule: continue, revise, or abandon

Continue H-SYM only if all of the following are achieved:

- a physically justified symmetry group is defined, rather than chosen for mathematical convenience;
- the candidate descriptor survives encoding, intervention, and temporal robustness checks;
- it adds explanatory or predictive information beyond IIT 4.0 and relevant dynamical baselines;
- it yields at least one preregisterable empirical prediction that differs from existing theories;
- the prediction survives an adversarial test with explicit failure criteria.

Revise H-SYM if it captures a real structural invariant but does not support a phenomenal interpretation. It may still be useful as a theory of causal organization.

Abandon the proposed bridge claim if the candidate descriptor is reducible to already-known causal quantities, fails matched counterexamples, or produces no distinct empirical prediction after reasonable operationalizations have been tested.

## 7. Primary sources and reproducibility references

1. Albantakis, L. et al. (2023). “Integrated information theory (IIT) 4.0: Formulating the properties of phenomenal existence in physical terms.” *PLOS Computational Biology*, 19(10), e1011465. https://doi.org/10.1371/journal.pcbi.1011465
2. Mayner, W. G. P. et al. (2018). “PyPhi: A toolbox for integrated information theory.” *PLOS Computational Biology*, 14(7), e1006343. https://doi.org/10.1371/journal.pcbi.1006343
3. PyPhi source repository and version/migration documentation: https://github.com/wmayner/pyphi
4. Cogitate Consortium (2025). “Adversarial testing of global neuronal workspace and integrated information theories of consciousness.” *Nature*, 642, 133–142. https://doi.org/10.1038/s41586-025-08888-1
5. COGITATE analysis repository: https://github.com/Cogitate-consortium/cogitate-msp1
6. COGITATE experiment acquisition code: https://github.com/Cogitate-consortium/cogitate-experiment-code

## 8. Scope note

This document is a benchmark specification and critical literature-to-project comparison. It does not claim that PyPhi was executed, that COGITATE data were reanalysed, or that a new theory was validated. The next computational deliverable should be the pinned, reproducible Stage A/B comparison—not another unconstrained toy experiment and not a new book chapter.


## 9. PyPhi execution baseline and formalism-version correction

The executable reference baseline now lives in [`benchmarks/pyphi-reference/`](pyphi-reference/README.md), with a GitHub Actions workflow at [`.github/workflows/pyphi-reference-benchmark.yml`](../.github/workflows/pyphi-reference-benchmark.yml).

**Version precision:** current PyPhi documentation distinguishes `IIT_4_0_2023` from `IIT_4_0_2026`. The latter incorporates a subsequent formalism update, including the intrinsic-information requirement for system integrated information. These are not interchangeable labels. The benchmark therefore runs both formalisms on the exact same published example, state, and candidate subset, and records the resolved PyPhi version.

The repository does not yet claim numerical outputs from this run. Those claims require a successful Actions run and its uploaded raw-results artifact. The executable baseline is a software/reproducibility check; it is not yet the matched-system test described in Sections 4B–4D.


## 10. Executable PyPhi and matched-pair implementation

The reference runner and the first finite matched-pair search are now implemented under [`benchmarks/pyphi-reference/`](pyphi-reference/README.md).

- The reference runner analyzes the documented three-unit IIT 4.0 example under the 2023 and 2026 formalisms on the same substrate, state, and subset.
- Experiment 003 enumerates all 27 assignments of AND/OR/XOR update rules to a fixed three-node, off-diagonal complete directed topology and analyzes each under both formalisms (54 planned analyses).
- B1 is explicitly a match on rounded `phi_system`, `big_phi_structure`, distinction count, and relation count—not full CES identity.
- B2 matches symmetry-group order while requiring different TPM fingerprints and different IIT summaries.
- The full TPM permutation group, raw per-network outputs, and limitations are retained in the JSON/CSV outputs.

**Execution status:** implementation is committed, but no successful workflow run or result artifact has yet been verified. Therefore no numerical result from either PyPhi runner is claimed. See [Experiment 003 protocol](../experiments/phenomenality/EXPERIMENT_003_MATCHED_PAIRS.md).

This small family is a software and counterexample search, not a phenomenal measurement, not a validation of H-SYM, and not a solution to E1/E2/E3.


### State-robustness companion

Experiment 004 repeats the exhaustive 27-network design with AND/OR/XNOR and the shared nonzero fixed point 111. It tests whether the zero `phi_system` values observed under the Experiment 003 state/family were specific to that choice. Its protocol is [here](../experiments/phenomenality/EXPERIMENT_004_NONZERO_STATE.md). Results are not reported until the combined pinned-environment workflow completes successfully.


### Stochastic robustness stage

Experiment 005 adds independent symmetric output noise (`epsilon = 0.05` and `0.15`) to the 27-network AND/OR/XOR family. Every TPM entry is strictly between zero and one, so the common state 011 is reachable in every model. The two formalisms are tested separately at each noise level (108 analyses). See [the protocol](../experiments/phenomenality/EXPERIMENT_005_STOCHASTIC_ROBUSTNESS.md). The workflow enforces the exact Python/package lock before uploading artifacts.


### Verified numerical outputs

The first completed numerical results, including the reference formalism comparison, deterministic matched-pair searches, and stochastic robustness search, are summarized in [the PyPhi results report](../experiments/phenomenality/PYPHI_IIT4_RESULTS.md). Raw CSV/JSON outputs are attached to the linked successful GitHub Actions run in that report.


### Structure-level matching (Experiment 006)

Experiment 006 compares PyPhi cause-effect structures up to node relabeling using `pyphi.automorphism.are_structures_isomorphic()`. It searches for B1-CES (isomorphic structures with different TPM symmetry-group orders) and B2-CES (same symmetry order with non-isomorphic structures). This is stronger than matching only scalar/count summaries, but PyPhi's documented `structure_signature` omits full repertoires and partitions; the protocol does not overstate it as unrestricted causal-object identity. [Protocol](../experiments/phenomenality/EXPERIMENT_006_CES_ISOMORPHISM.md).
