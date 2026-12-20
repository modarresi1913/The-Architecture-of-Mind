#!/usr/bin/env python3
"""Stochastic robustness experiment: noisy Boolean TPMs at a common reachable state."""
from __future__ import annotations

import csv
import hashlib
import itertools
import json
import math
from pathlib import Path

import numpy as np
import pyphi

OUT = Path(__file__).resolve().parent / "results"
OUT.mkdir(parents=True, exist_ok=True)
FORMALISMS = ("IIT_4_0_2023", "IIT_4_0_2026")
GATES = ("and", "or", "xor")
NOISE_LEVELS = (0.05, 0.15)
STATE = (0, 1, 1)
CM = np.ones((3, 3), dtype=int) - np.eye(3, dtype=int)


def gate_value(name: str, values: tuple[int, int]) -> int:
    a, b = values
    if name == "and":
        return a & b
    if name == "or":
        return a | b
    if name == "xor":
        return a ^ b
    raise ValueError(name)


def make_tpm(gates: tuple[str, str, str], epsilon: float) -> np.ndarray:
    """Noisy state-by-node TPM in PyPhi little-endian state order."""
    tpm = np.zeros((8, 3), dtype=float)
    for state_index in range(8):
        state = tuple((state_index >> i) & 1 for i in range(3))
        for target in range(3):
            inputs = tuple(state[j] for j in range(3) if j != target)
            logical_output = gate_value(gates[target], inputs)
            tpm[state_index, target] = (1.0 - epsilon) if logical_output else epsilon
    return tpm


def permute_state(state: tuple[int, ...], permutation: tuple[int, ...]) -> tuple[int, ...]:
    moved = [0] * len(state)
    for old, new in enumerate(permutation):
        moved[new] = state[old]
    return tuple(moved)


def state_index(state: tuple[int, ...]) -> int:
    return sum(bit << i for i, bit in enumerate(state))


def symmetry_group(tpm: np.ndarray) -> list[tuple[int, ...]]:
    """Automorphisms preserving wiring and the complete stochastic TPM."""
    group = []
    for p in itertools.permutations(range(3)):
        valid = True
        for old_state_index in range(8):
            old_state = tuple((old_state_index >> i) & 1 for i in range(3))
            new_state_index = state_index(permute_state(old_state, p))
            for old_node in range(3):
                for other in range(3):
                    if CM[old_node, other] != CM[p[old_node], p[other]]:
                        valid = False
                        break
                if not valid or not np.isclose(
                    tpm[old_state_index, old_node],
                    tpm[new_state_index, p[old_node]],
                    atol=0.0,
                    rtol=0.0,
                ):
                    valid = False
                    break
            if not valid:
                break
        if valid:
            group.append(p)
    return group


def fingerprint(tpm: np.ndarray) -> str:
    return hashlib.sha256(np.asarray(tpm, dtype="<f8").tobytes()).hexdigest()


def count_distinctions(ces) -> int:
    return sum(1 for _ in ces.distinctions)


def summary_signature(row: dict) -> tuple:
    return (
        round(row["phi_system"], 10),
        round(row["big_phi_structure"], 10),
        row["distinctions"],
        row["relations"],
    )


def main() -> None:
    pyphi.config.progress_bars = False
    rows = []
    for epsilon in NOISE_LEVELS:
        for gates in itertools.product(GATES, repeat=3):
            tpm = make_tpm(gates, epsilon)
            substrate = pyphi.Substrate(tpm=tpm, cm=CM, node_labels=("A", "B", "C"))
            group = symmetry_group(tpm)
            model_id = "".join(g[0].upper() for g in gates)
            for formalism in FORMALISMS:
                analysis = pyphi.analyze(substrate, state=STATE, formalism=formalism)
                if analysis.formalism != formalism:
                    raise RuntimeError(f"Requested {formalism}, received {analysis.formalism}")
                phi = float(analysis.phi)
                big_phi = float(analysis.big_phi)
                if not math.isfinite(phi) or not math.isfinite(big_phi):
                    raise RuntimeError(f"Non-finite IIT result for {model_id}/{formalism}/{epsilon}")
                rows.append({
                    "model_id": model_id,
                    "noise_epsilon": epsilon,
                    "gates_A_B_C": ",".join(gates),
                    "formalism": formalism,
                    "state": "011",
                    "phi_system": phi,
                    "big_phi_structure": big_phi,
                    "distinctions": count_distinctions(analysis.ces),
                    "relations": int(analysis.ces.relations.num_relations()),
                    "symmetry_group_order": len(group),
                    "symmetry_group": ";".join("".join(map(str, p)) for p in group),
                    "tpm_sha256": fingerprint(tpm),
                    "connectivity_matrix": CM.tolist(),
                })

    if len(rows) != 108:
        raise RuntimeError(f"Expected 108 analyses, got {len(rows)}")

    matched_b1 = []
    matched_b2 = []
    for formalism in FORMALISMS:
        for epsilon in NOISE_LEVELS:
            subset = [
                r for r in rows
                if r["formalism"] == formalism and r["noise_epsilon"] == epsilon
            ]
            for a, b in itertools.combinations(subset, 2):
                sig_a, sig_b = summary_signature(a), summary_signature(b)
                if sig_a == sig_b and a["symmetry_group_order"] != b["symmetry_group_order"]:
                    matched_b1.append({
                        "noise_epsilon": epsilon,
                        "formalism": formalism,
                        "model_a": a["model_id"],
                        "model_b": b["model_id"],
                        "iit_summary": sig_a,
                        "symmetry_order_a": a["symmetry_group_order"],
                        "symmetry_order_b": b["symmetry_group_order"],
                        "interpretation": "equal IIT summary, different symmetry-group order; not full CES identity",
                    })
                if (
                    a["symmetry_group_order"] == b["symmetry_group_order"]
                    and a["tpm_sha256"] != b["tpm_sha256"]
                    and sig_a != sig_b
                ):
                    matched_b2.append({
                        "noise_epsilon": epsilon,
                        "formalism": formalism,
                        "model_a": a["model_id"],
                        "model_b": b["model_id"],
                        "iit_summary_a": sig_a,
                        "iit_summary_b": sig_b,
                        "symmetry_order": a["symmetry_group_order"],
                        "interpretation": "same symmetry-group order, different TPM and IIT summary",
                    })

    csv_path = OUT / "matched_pairs_005.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

    result = {
        "experiment": "005_three_node_stochastic_noise_robustness",
        "pyphi_version": getattr(pyphi, "__version__", "unknown"),
        "network_count_per_noise_level": 27,
        "noise_levels": NOISE_LEVELS,
        "formalism_count": len(FORMALISMS),
        "analysis_count": len(rows),
        "state": STATE,
        "gate_family": GATES,
        "connectivity_matrix": CM.tolist(),
        "matching_rule": {
            "B1": "equal rounded phi/big_phi and equal distinction/relation counts, but different symmetry-group order",
            "B2": "equal symmetry-group order, different TPM fingerprint, and different rounded IIT summary",
        },
        "B1_summary_matched_pairs": matched_b1,
        "B2_same_symmetry_order_pairs": matched_b2,
        "limitations": [
            "Three binary nodes and a restricted 27-network family at each noise level.",
            "Every TPM entry is strictly between zero and one, so all eight states are reachable.",
            "The selected state 011 is shared across all stochastic models.",
            "B1 matches only scalar/count summaries, not full CES identity.",
            "Equal group order is weaker than equality of the full group representation.",
            "TPM automorphisms are not automatically physical or gauge symmetries.",
            "IIT quantities are theory-internal outputs, not independent phenomenal measurements.",
        ],
        "rows": rows,
    }
    (OUT / "matched_pairs_005.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(json.dumps({k: v for k, v in result.items() if k != "rows"}, indent=2))


if __name__ == "__main__":
    main()
