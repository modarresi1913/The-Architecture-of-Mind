#!/usr/bin/env python3
"""Exhaustive 3-node Boolean-network test of symmetry vs causal distinguishability.

Exploratory falsification experiment. It does NOT measure or establish phenomenal
experience. All 64 directed, unweighted, loop-free 3-node adjacency matrices are
enumerated. For each graph, state signatures are generated under node-clamp
interventions and three update rules.
"""
import itertools
import numpy as np
import pandas as pd
from pathlib import Path

N = 3
T = 5
STATES = list(itertools.product([0, 1], repeat=N))
PERMS = list(itertools.permutations(range(N)))

def adjacency_from_mask(mask):
    A = np.zeros((N, N), dtype=int)
    k = 0
    for i in range(N):
        for j in range(N):
            if i == j:
                continue
            A[i, j] = (mask >> k) & 1
            k += 1
    return A

def automorphism_count(A):
    return sum(np.array_equal(A[np.ix_(p, p)], A) for p in PERMS)

def step(x, A, clamp, rule):
    y = np.zeros(N, dtype=int)
    for j in range(N):
        if clamp is not None and j == clamp[0]:
            y[j] = clamp[1]
            continue
        indeg = int(A[:, j].sum())
        active = int(np.dot(x, A[:, j]))
        if rule == "or":
            y[j] = 1 if active > 0 else x[j]
        elif rule == "parity":
            y[j] = (active % 2) if indeg else x[j]
        elif rule == "majority":
            if active > indeg / 2:
                y[j] = 1
            elif active < indeg / 2:
                y[j] = 0
            else:
                y[j] = x[j]
        else:
            raise ValueError(rule)
    return y

def response_signature(A, initial, rule):
    result = []
    for node in range(N):
        for value in (0, 1):
            x = np.array(initial, dtype=int)
            for _ in range(T):
                x = step(x, A, (node, value), rule)
                result.extend(x.tolist())
    return np.asarray(result, dtype=int)

def causal_distinguishability(A, rule):
    signatures = np.asarray([response_signature(A, s, rule) for s in STATES])
    distances = [
        np.mean(signatures[i] != signatures[j])
        for i in range(len(STATES))
        for j in range(i + 1, len(STATES))
    ]
    return float(np.mean(distances)), len({tuple(row) for row in signatures})

def main():
    rows = []
    for mask in range(2 ** (N * (N - 1))):
        A = adjacency_from_mask(mask)
        aut = automorphism_count(A)
        for rule in ("or", "parity", "majority"):
            D, n_sig = causal_distinguishability(A, rule)
            rows.append({
                "mask": mask,
                "edges": int(A.sum()),
                "automorphisms": aut,
                "symmetry_breaking_index": 1.0 / aut,
                "update_rule": rule,
                "causal_distinguishability_D": D,
                "distinct_state_signatures": n_sig,
            })
    df = pd.DataFrame(rows)
    root = Path(__file__).resolve().parent
    df.to_csv(root / "all_192_conditions.csv", index=False)
    summary = (df.groupby(["update_rule", "automorphisms"])
                 .agg(n=("mask", "count"),
                      mean_D=("causal_distinguishability_D", "mean"),
                      sd_D=("causal_distinguishability_D", "std"),
                      mean_distinct_signatures=("distinct_state_signatures", "mean"))
                 .reset_index())
    summary.to_csv(root / "group_summary.csv", index=False)
    correlations = []
    for rule, g in df.groupby("update_rule"):
        correlations.append({
            "update_rule": rule,
            "pearson_automorphisms_vs_D": g[["automorphisms", "causal_distinguishability_D"]].corr().iloc[0, 1],
            "spearman_automorphisms_vs_D": g[["automorphisms", "causal_distinguishability_D"]].corr(method="spearman").iloc[0, 1],
            "D_min": g.causal_distinguishability_D.min(),
            "D_max": g.causal_distinguishability_D.max(),
        })
    pd.DataFrame(correlations).to_csv(root / "sensitivity_summary.csv", index=False)
    print("Enumerated graphs:", df["mask"].nunique())
    print("Conditions:", len(df))
    print(pd.DataFrame(correlations).to_string(index=False))

if __name__ == "__main__":
    main()