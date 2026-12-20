#!/usr/bin/env python3
"""Pairwise IIT cause-effect-structure isomorphism test for Experiment 006."""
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
STATE = (0, 0, 0)
CM = np.ones((3, 3), dtype=int) - np.eye(3, dtype=int)


def gate_value(name: str, a: int, b: int) -> int:
    if name == "and":
        return a & b
    if name == "or":
        return a | b
    if name == "xor":
        return a ^ b
    raise ValueError(name)


def make_tpm(gates: tuple[str, str, str]) -> np.ndarray:
    tpm = np.zeros((8, 3), dtype=float)
    for state_index in range(8):
        state = tuple((state_index >> i) & 1 for i in range(3))
        for target in range(3):
            inputs = tuple(state[j] for j in range(3) if j != target)
            tpm[state_index, target] = gate_value(gates[target], *inputs)
    return tpm


def symmetry_group_order(tpm: np.ndarray) -> tuple[int, tuple]:
    group = []
    for p in itertools.permutations(range(3)):
        valid = True
        for old_state_index in range(8):
            old_state = tuple((old_state_index >> i) & 1 for i in range(3))
            new_state = [0, 0, 0]
            for old, new in enumerate(p):
                new_state[new] = old_state[old]
            new_state_index = sum(bit << i for i, bit in enumerate(new_state))
            for old_node in range(3):
                for other in range(3):
                    if CM[old_node, other] != CM[p[old_node], p[other]]:
                        valid = False
                        break
                if not valid or tpm[old_state_index, old_node] != tpm[new_state_index, p[old_node]]:
                    valid = False
                    break
            if not valid:
                break
        if valid:
            group.append(p)
    return len(group), tuple(group)


def signature_hash(ces) -> str:
    signature = structure_signature(ces)
    return hashlib.sha256(repr(signature).encode("utf-8")).hexdigest()


def summary_signature(analysis) -> tuple:
    ces = analysis.ces
    return (
        round(float(analysis.phi), 10),
        round(float(analysis.big_phi), 10),
        sum(1 for _ in ces.distinctions),
        int(ces.relations.num_relations()),
    )


def main() -> None:
    pyphi.config.progress_bars = False
    models = {}
    ces_by_formalism = {f: {} for f in FORMALISMS}
    rows = []

    for gates in itertools.product(GATES, repeat=3):
        model_id = "".join(g[0].upper() for g in gates)
        tpm = make_tpm(gates)
        group_order, group = symmetry_group_order(tpm)
        substrate = pyphi.Substrate(tpm=tpm, cm=CM, node_labels=("A", "B", "C"))
        pyphi_group = substrate_automorphisms(substrate)
        if len(pyphi_group) != group_order:
            raise RuntimeError(f"Manual/PyPhi automorphism mismatch for {model_id}: {group_order} vs {len(pyphi_group)}")
        models[model_id] = {
            "gates": ",".join(gates),
            "group_order": group_order,
            "pyphi_group_order": len(pyphi_group),
            "group": group,
            "tpm_sha256": hashlib.sha256(np.asarray(tpm, dtype="<f8").tobytes()).hexdigest(),
        }

        for formalism in FORMALISMS:
            analysis = pyphi.analyze(substrate, state=STATE, formalism=formalism)
            if analysis.formalism != formalism:
                raise RuntimeError(f"Requested {formalism}, received {analysis.formalism}")
            if not math.isfinite(float(analysis.phi)) or not math.isfinite(float(analysis.big_phi)):
                raise RuntimeError(f"Non-finite result for {model_id}/{formalism}")
            ces_by_formalism[formalism][model_id] = analysis.ces
            sig = summary_signature(analysis)
            rows.append({
                "model_id": model_id,
                "gates_A_B_C": ",".join(gates),
                "formalism": formalism,
                "state": "000",
                "phi_system": float(analysis.phi),
                "big_phi_structure": float(analysis.big_phi),
                "distinctions": sig[2],
                "relations": sig[3],
                "symmetry_group_order": group_order,
                "pyphi_substrate_automorphism_order": len(pyphi_group),
                "symmetry_group": ";".join("".join(map(str, p)) for p in group),
                "tpm_sha256": models[model_id]["tpm_sha256"],
                "structure_signature_sha256": signature_hash(analysis.ces),
            })

    pair_rows = []
    b1_ces = []
    b2_ces = []
    for formalism in FORMALISMS:
        ids = sorted(models)
        for model_a, model_b in itertools.combinations(ids, 2):
            ces_a = ces_by_formalism[formalism][model_a]
            ces_b = ces_by_formalism[formalism][model_b]
            iso = bool(are_structures_isomorphic(ces_a, ces_b))
            ga = models[model_a]["group_order"]
            gb = models[model_b]["group_order"]
            sa = next(r for r in rows if r["model_id"] == model_a and r["formalism"] == formalism)
            sb = next(r for r in rows if r["model_id"] == model_b and r["formalism"] == formalism)
            same_summary = (
                round(sa["phi_system"], 10) == round(sb["phi_system"], 10)
                and round(sa["big_phi_structure"], 10) == round(sb["big_phi_structure"], 10)
                and sa["distinctions"] == sb["distinctions"]
                and sa["relations"] == sb["relations"]
            )
            pair = {
                "formalism": formalism,
                "model_a": model_a,
                "model_b": model_b,
                "symmetry_order_a": ga,
                "symmetry_order_b": gb,
                "ces_isomorphic_up_to_node_relabeling": iso,
                "same_summary": same_summary,
                "tpm_a_sha256": models[model_a]["tpm_sha256"],
                "tpm_b_sha256": models[model_b]["tpm_sha256"],
            }
            pair_rows.append(pair)
            if iso and ga != gb:
                b1_ces.append({
                    **pair,
                    "interpretation": "PyPhi structure signatures are isomorphic up to node relabeling, while TPM symmetry-group orders differ",
                })
            if ga == gb and not iso:
                b2_ces.append({
                    **pair,
                    "interpretation": "same TPM symmetry-group order, but PyPhi structure signatures are non-isomorphic",
                })

    if len(rows) != 54 or len(pair_rows) != 702:
        raise RuntimeError(f"Expected 54 analyses and 702 pair checks; got {len(rows)} and {len(pair_rows)}")

    with (OUT / "experiment_006_ces_rows.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    with (OUT / "experiment_006_ces_pairs.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(pair_rows[0]))
        writer.writeheader()
        writer.writerows(pair_rows)

    result = {
        "experiment": "006_pyphi_ces_isomorphism_vs_tpm_symmetry",
        "pyphi_version": getattr(pyphi, "__version__", "unknown"),
        "network_count": 27,
        "analysis_count": len(rows),
        "pairwise_isomorphism_checks": len(pair_rows),
        "state": STATE,
        "gate_family": GATES,
        "formalism_count": len(FORMALISMS),
        "B1_CES_isomorphic_but_symmetry_order_different": b1_ces,
        "B2_same_symmetry_order_but_CES_nonisomorphic": b2_ces,
        "interpretation_limit": (
            "PyPhi structure_signature includes distinction mechanisms, mechanism states, "
            "cause/effect purviews and specified states, distinction phi, relation member "
            "mechanisms and relation phi. It does not include full repertoires or partitions; "
            "therefore this is a stronger structural comparison than scalar/count matching, "
            "but not identity of every underlying causal object."
        ),
        "limitations": [
            "Three binary units and a restricted 27-network deterministic family.",
            "The common state 000 is a fixed point in this family.",
            "The TPM automorphism group is not automatically a physical or gauge symmetry.",
            "The PyPhi structure isomorphism is defined at the documented structure_signature resolution.",
            "No independent phenomenal ground truth is included.",
        ],
        "rows": rows,
        "pair_rows": pair_rows,
    }
    (OUT / "experiment_006_ces_isomorphism.json").write_text(
        json.dumps(result, indent=2), encoding="utf-8"
    )
    print(json.dumps({k: v for k, v in result.items() if k not in ("rows", "pair_rows")}, indent=2))


if __name__ == "__main__":
    main()
