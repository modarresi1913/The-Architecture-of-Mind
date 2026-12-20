#!/usr/bin/env python3
"""Pinned PyPhi reference run for the Architecture of Mind benchmark.

Runs the same published three-unit IIT 4.0 example under the 2023 formalism
and the current 2026 formalism. This is a reference baseline, not a test of
phenomenal consciousness and not evidence for the project's bridge hypothesis.
"""
from __future__ import annotations

import csv
import json
import itertools
import math
from pathlib import Path

import numpy as np
import pyphi

OUT = Path(__file__).resolve().parent / "results"
OUT.mkdir(parents=True, exist_ok=True)

# The connectivity matrix is transcribed from the worked example in the
# current PyPhi theory documentation (units A, B, C).
CONNECTIVITY = np.array([
    [1, 1, 1],
    [1, 1, 0],
    [0, 1, 1],
], dtype=int)

def automorphisms(matrix: np.ndarray) -> list[tuple[int, ...]]:
    n = matrix.shape[0]
    return [
        p for p in itertools.permutations(range(n))
        if np.array_equal(matrix[np.ix_(p, p)], matrix)
    ]

def main() -> None:
    pyphi.config.progress_bars = False
    substrate = pyphi.examples.iit4_2023_fig1a_substrate()
    state = (0, 1, 1)
    subset = (0, 1)

    rows = []
    for formalism in ("IIT_4_0_2023", "IIT_4_0_2026"):
        analysis = pyphi.analyze(
            substrate,
            state=state,
            subset=subset,
            formalism=formalism,
        )
        if analysis.formalism != formalism:
            raise RuntimeError(
                f"Requested {formalism}, received {analysis.formalism}"
            )
        rows.append({
            "pyphi_version": getattr(pyphi, "__version__", "unknown"),
            "formalism": formalism,
            "state": "".join(map(str, state)),
            "subset_indices": ",".join(map(str, subset)),
            "phi_system": float(analysis.phi),
            "big_phi_structure": float(analysis.big_phi),
            "distinctions": len(analysis.ces.distinctions),
            "relations": int(analysis.ces.relations.num_relations()),
            "connectivity_automorphism_count": len(automorphisms(CONNECTIVITY)),
            "connectivity_matrix": CONNECTIVITY.tolist(),
            "scope_note": "IIT output is not an independently measured phenomenal variable",
        })

    # Fail closed: never publish a partial or non-finite baseline as valid.
    expected_formalisms = {"IIT_4_0_2023", "IIT_4_0_2026"}
    observed_formalisms = {row["formalism"] for row in rows}
    if observed_formalisms != expected_formalisms or len(rows) != 2:
        raise RuntimeError(f"Unexpected formalism coverage: {observed_formalisms}")
    if len({row["pyphi_version"] for row in rows}) != 1:
        raise RuntimeError("Formalism runs resolved to different PyPhi versions")
    for row in rows:
        for key in ("phi_system", "big_phi_structure"):
            if not math.isfinite(row[key]):
                raise RuntimeError(f"Non-finite {key} for {row['formalism']}: {row[key]}")

    csv_path = OUT / "pyphi_reference_results.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

    payload = {
        "pyphi_version": getattr(pyphi, "__version__", "unknown"),
        "example": "pyphi.examples.iit4_2023_fig1a_substrate",
        "state": state,
        "subset": subset,
        "rows": rows,
        "interpretation": (
            "Formalism-version comparison on one fixed substrate/state/subset. "
            "Not a comparison with a phenomenal ground truth."
        ),
    }
    (OUT / "pyphi_reference_results.json").write_text(
        json.dumps(payload, indent=2), encoding="utf-8"
    )
    print(json.dumps(payload, indent=2))

if __name__ == "__main__":
    main()
