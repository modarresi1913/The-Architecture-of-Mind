# Experiment 004 — nonzero-state robustness companion

**Status:** implementation committed; execution is pending the workflow run triggered by this commit.

Experiment 003 analyzed the AND/OR/XOR family at the common fixed point 000. In that run, the 2026 formalism returned `phi_system = 0` for all 27 networks. That is a state/family-specific outcome and limits what Experiment 003 alone can say about the 2026 system-level quantity.

Experiment 004 changes both the Boolean family and the common fixed point:

- Gates: AND, OR, XNOR.
- Same fixed off-diagonal complete directed three-node wiring.
- 27 networks (all ordered assignments of the three gates to A/B/C).
- State: 111, which is a fixed point for every network in this family.
- Both IIT 4.0 formalisms, yielding 54 additional analyses.

The same complete-TPM permutation group and B1/B2 summary-matching rules are used. B1 remains a scalar/count-summary match, not full CES identity. B2 remains equality of group order, not equality of the complete group representation.

The purpose is to test whether the zero `phi_system` result in Experiment 003 was specific to its common fixed state and gate family. It is not a direct test of experience and cannot establish a psychophysical bridge.

Outputs: `results/matched_pairs_004.csv` and `results/matched_pairs_004.json`.
