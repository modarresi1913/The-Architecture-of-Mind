#!/usr/bin/env python3
"""Four-node stochastic ring: compare full TPM symmetry actions with PyPhi CES isomorphism."""
from __future__ import annotations

import csv
import hashlib
import itertools
import json
import math
from pathlib import Path

import numpy as np
import pyphi
from pyphi.automorphism import are_structures_isomorphic, structure_signature, substrate_automorphisms

OUT = Path(__file__).resolve().parent / "results"
OUT.mkdir(parents=True, exist_ok=True)
FORMALISMS = ("IIT_4_0_2023", "IIT_4_0_2026")
GATES = ("and", "or", "xor")
N = 4
STATE = (0, 1, 0, 1)
EPSILON = 0.10
CM = np.zeros((N, N), dtype=int)
for i in range(N):
    CM[i, (i - 1) % N] = 1
    CM[i, (i + 1) % N] = 1
PERMUTATIONS = tuple(itertools.permutations(range(N)))


def gate_value(name: str, a: int, b: int) -> int:
    if name == "and":
        return a & b
    if name == "or":
        return a | b
    if name == "xor":
        return a ^ b
    raise ValueError(name)


def permute_state(state: tuple[int, ...], p: tuple[int, ...]) -> tuple[int, ...]:
    moved = [0] * N
    for old, new in enumerate(p):
        moved[new] = state[old]
    return tuple(moved)


def state_index(state: tuple[int, ...]) -> int:
    return sum(bit << i for i, bit in enumerate(state))


def make_tpm(gates: tuple[str, ...]) -> np.ndarray:
    tpm = np.zeros((2**N, N), dtype=float)
    for index in range(2**N):
        state = tuple((index >> i) & 1 for i in range(N))
        for target in range(N):
            logical = gate_value(gates[target], state[(target - 1) % N], state[(target + 1) % N])
            tpm[index, target] = (1.0 - EPSILON) if logical else EPSILON
    return tpm


def dihedral_permutations() -> tuple[tuple[int, ...], ...]:
    return tuple(
        tuple((i + k) % N for i in range(N)) for k in range(N)
    ) + tuple(
        tuple((k - i) % N for i in range(N)) for k in range(N)
    )


def canonical_gate_families() -> list[tuple[str, ...]]:
    representatives = set()
    for gates in itertools.product(GATES, repeat=N):
        variants = []
        for p in dihedral_permutations():
            moved = [None] * N
            for old, new in enumerate(p):
                moved[new] = gates[old]
            variants.append(tuple(moved))
        representatives.add(min(variants))
    return sorted(representatives)


def full_symmetry_group(tpm: np.ndarray) -> list[tuple[int, ...]]:
    group = []
    for p in PERMUTATIONS:
        valid = True
        for old_index in range(2**N):
            old_state = tuple((old_index >> i) & 1 for i in range(N))
            new_index = state_index(permute_state(old_state, p))
            for old_node in range(N):
                if not np.array_equal(CM[old_node], CM[p[old_node]]):
                    valid = False
                    break
                if not np.isclose(tpm[old_index, old_node], tpm[new_index, p[old_node]], atol=0.0, rtol=0.0):
                    valid = False
                    break
            if not valid:
                break
        if valid:
            group.append(p)
    return group


def conjugacy_canonical_group(group: list[tuple[int, ...]]) -> str:
    """Canonicalize the complete permutation action under arbitrary node relabeling."""
    encodings = []
    for q in PERMUTATIONS:
        q_inv = [0] * N
        for old, new in enumerate(q):
            q_inv[new] = old
        conjugated = []
        for g in group:
            # q o g o q^{-1}, with all permutations represented old-index -> new-index.
            h = tuple(q[g[q_inv[i]]] for i in range(N))
            conjugated.append(h)
        encodings.append(tuple(sorted(conjugated)))
    canonical = min(encodings)
    return json.dumps(canonical, separators=(",", ":"))


def sha256_text(value: str) -> str:
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def signature_hash(ces) -> str:
    return sha256_text(repr(structure_signature(ces)))


def main() -> None:
    pyphi.config.progress_bars = False
    representatives = canonical_gate_families()
    if len(representatives) != 21:
        raise RuntimeError(f"Expected 21 dihedral gate orbits, got {len(representatives)}")

    models = {}
    ces_by_formalism = {f: {} for f in FORMALISMS}
    rows = []

    for gates in representatives:
        model_id = "".join(g[0].upper() for g in gates)
        tpm = make_tpm(gates)
        group = full_symmetry_group(tpm)
        substrate = pyphi.Substrate(
            tpm=tpm, cm=CM, node_labels=("A", "B", "C", "D")
        )
        pyphi_group = substrate_automorphisms(substrate)
        if len(pyphi_group) != len(group):
            raise RuntimeError(
                f"Manual/PyPhi group-order mismatch for {model_id}: "
                f"{len(group)} vs {len(pyphi_group)}"
            )
        group_json = json.dumps(sorted(group), separators=(",", ":"))
        group_conjugacy = conjugacy_canonical_group(group)
        tpm_hash = hashlib.sha256(np.asarray(tpm, dtype="<f8").tobytes()).hexdigest()
        models[model_id] = {
            "gates": ",".join(gates),
            "group": group,
            "group_order": len(group),
            "group_action_sha256": sha256_text(group_conjugacy),
            "group_action_conjugacy_signature": group_conjugacy,
            "tpm_sha256": tpm_hash,
        }

        for formalism in FORMALISMS:
            analysis = pyphi.analyze(substrate, state=STATE, formalism=formalism)
            if analysis.formalism != formalism:
                raise RuntimeError(f"Requested {formalism}, received {analysis.formalism}")
            phi = float(analysis.phi)
            big_phi = float(analysis.big_phi)
            if not math.isfinite(phi) or not math.isfinite(big_phi):
                raise RuntimeError(f"Non-finite IIT output for {model_id}/{formalism}")
            ces_by_formalism[formalism][model_id] = analysis.ces
            rows.append({
                "model_id": model_id,
                "gates_A_B_C_D": ",".join(gates),
                "formalism": formalism,
                "state": "".join(map(str, STATE)),
                "noise_epsilon": EPSILON,
                "phi_system": phi,
                "big_phi_structure": big_phi,
                "distinctions": sum(1 for _ in analysis.ces.distinctions),
                "relations": int(analysis.ces.relations.num_relations()),
                "symmetry_group_order": len(group),
                "group_action_sha256": models[model_id]["group_action_sha256"],
                "tpm_sha256": tpm_hash,
                "structure_signature_sha256": signature_hash(analysis.ces),
            })

    pair_rows = []
    b1_full_action = []
    b2_full_action = []
    b2_group_order = []
    ids = sorted(models)
    for formalism in FORMALISMS:
        row_by_id = {r["model_id"]: r for r in rows if r["formalism"] == formalism}
        for model_a, model_b in itertools.combinations(ids, 2):
            iso = bool(are_structures_isomorphic(
                ces_by_formalism[formalism][model_a],
                ces_by_formalism[formalism][model_b],
            ))
            a, b = models[model_a], models[model_b]
            same_action = a["group_action_sha256"] == b["group_action_sha256"]
            pair = {
                "formalism": formalism,
                "model_a": model_a,
                "model_b": model_b,
                "ces_isomorphic_up_to_node_relabeling": iso,
                "same_full_group_action_up_to_conjugacy": same_action,
                "group_order_a": a["group_order"],
                "group_order_b": b["group_order"],
                "tpm_a_sha256": a["tpm_sha256"],
                "tpm_b_sha256": b["tpm_sha256"],
            }
            pair_rows.append(pair)
            if iso and not same_action:
                b1_full_action.append({
                    **pair,
                    "interpretation": "isomorphic PyPhi CES signatures but different complete TPM permutation-group actions up to relabeling",
                })
            if same_action and not iso:
                b2_full_action.append({
                    **pair,
                    "interpretation": "same complete TPM permutation-group action up to relabeling but non-isomorphic PyPhi CES signatures",
                })
            if a["group_order"] == b["group_order"] and not iso:
                b2_group_order.append(pair)

    expected_analyses = len(representatives) * len(FORMALISMS)
    expected_pairs = math.comb(len(representatives), 2) * len(FORMALISMS)
    if len(rows) != expected_analyses or len(pair_rows) != expected_pairs:
        raise RuntimeError(
            f"Count mismatch: analyses={len(rows)}/{expected_analyses}, "
            f"pairs={len(pair_rows)}/{expected_pairs}"
        )

    with (OUT / "experiment_007_four_node_rows.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    with (OUT / "experiment_007_four_node_pairs.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(pair_rows[0]))
        writer.writeheader()
        writer.writerows(pair_rows)

    result = {
        "experiment": "007_four_node_stochastic_ring_full_group_action_vs_ces",
        "pyphi_version": getattr(pyphi, "__version__", "unknown"),
        "node_count": N,
        "topology": "undirected four-cycle; each node receives its two ring-neighbor states",
        "gate_family": GATES,
        "gate_assignment_count_before_symmetry_reduction": len(GATES) ** N,
        "dihedral_orbit_count": len(representatives),
        "noise_epsilon": EPSILON,
        "state": STATE,
        "all_16_states_reachable": True,
        "analysis_count": len(rows),
        "pairwise_ces_isomorphism_checks": len(pair_rows),
        "formalism_count": len(FORMALISMS),
        "B1_CES_isomorphic_but_full_group_action_differs": b1_full_action,
        "B2_same_full_group_action_but_CES_nonisomorphic": b2_full_action,
        "B2_same_group_order_but_CES_nonisomorphic": b2_group_order,
        "models": [
            {
                "model_id": model_id,
                "gates": models[model_id]["gates"],
                "group_order": models[model_id]["group_order"],
                "group_action_sha256": models[model_id]["group_action_sha256"],
                "tpm_sha256": models[model_id]["tpm_sha256"],
            }
            for model_id in ids
        ],
        "interpretation_limits": [
            "The 21 representatives exhaust the 81 gate assignments only up to the ring's dihedral relabelings; they are not a sample of all four-node TPMs.",
            "The complete TPM-preserving permutation group is compared up to conjugacy, but the ring wiring is a stipulated abstract topology, not a demonstrated physical symmetry.",
            "PyPhi structure_signature omits full repertoires and partitions; CES isomorphism is only at that documented signature resolution.",
            "The shared state is 0101 and all states are reachable because epsilon is strictly between zero and one.",
            "IIT outputs are theory-internal quantities and are not independent phenomenal ground truth.",
            "No result here establishes E1, E2, E3, or a physical-to-phenomenal bridge.",
        ],
        "rows": rows,
        "pair_rows": pair_rows,
    }
    (OUT / "experiment_007_four_node_results.json").write_text(
        json.dumps(result, indent=2), encoding="utf-8"
    )
    print(json.dumps({k: v for k, v in result.items() if k not in ("rows", "pair_rows")}, indent=2))


if __name__ == "__main__":
    main()
