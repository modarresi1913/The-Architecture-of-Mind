#!/usr/bin/env python3
"""Experiment 002: invariance and intervention-basis sensitivity.

Tests relabeling invariance of the full intervention-basis statistic and its
sensitivity to restricting interventions to a single node. This is not a
consciousness or phenomenality measure.
"""
import itertools
from pathlib import Path
import numpy as np
import pandas as pd

N = 3
STATES = list(itertools.product([0, 1], repeat=N))
PERMS = list(itertools.permutations(range(N)))
RULES = ("or", "parity", "majority")
HORIZONS = (1, 2, 3, 5, 8)

def graph(mask):
    A = np.zeros((N, N), dtype=int)
    k = 0
    for i in range(N):
        for j in range(N):
            if i != j:
                A[i, j] = (mask >> k) & 1
                k += 1
    return A

def step(x, A, node, value, rule):
    y = np.zeros(N, dtype=int)
    for j in range(N):
        if j == node:
            y[j] = value
            continue
        indeg = int(A[:, j].sum())
        active = int(np.dot(x, A[:, j]))
        if rule == "or":
            y[j] = 1 if active > 0 else x[j]
        elif rule == "parity":
            y[j] = (active % 2) if indeg else x[j]
        elif rule == "majority":
            y[j] = 1 if active > indeg / 2 else (0 if active < indeg / 2 else x[j])
        else:
            raise ValueError(rule)
    return y

def signature(A, initial, rule, horizon, nodes):
    result = []
    for node in nodes:
        for value in (0, 1):
            x = np.array(initial, dtype=int)
            for _ in range(horizon):
                x = step(x, A, node, value, rule)
                result.extend(x.tolist())
    return np.asarray(result, dtype=int)

def distinguishability(A, rule, horizon, nodes):
    signatures = [signature(A, s, rule, horizon, nodes) for s in STATES]
    distances = [
        np.mean(signatures[i] != signatures[j])
        for i in range(8) for j in range(i + 1, 8)
    ]
    return float(np.mean(distances))

def main():
    rows = []
    for mask in range(64):
        A = graph(mask)
        for rule in RULES:
            for horizon in HORIZONS:
                full = distinguishability(A, rule, horizon, range(N))
                singles = [
                    distinguishability(A, rule, horizon, [node])
                    for node in range(N)
                ]
                rows.append({
                    "mask": mask, "rule": rule, "horizon": horizon,
                    "full_basis_D": full,
                    "node0_D": singles[0], "node1_D": singles[1],
                    "node2_D": singles[2],
                    "single_basis_range": max(singles) - min(singles),
                    "single_basis_mean": float(np.mean(singles)),
                })
    df = pd.DataFrame(rows)
    root = Path(__file__).resolve().parent
    df.to_csv(root / "experiment_002_condition_level.csv", index=False)
    summary = (df.groupby(["rule", "horizon"])
        .agg(mean_full_D=("full_basis_D", "mean"),
             sd_full_D=("full_basis_D", "std"),
             mean_single_basis_range=("single_basis_range", "mean"),
             max_single_basis_range=("single_basis_range", "max"))
        .reset_index())
    summary.to_csv(root / "experiment_002_summary.csv", index=False)

    deviations = []
    for mask in range(64):
        A = graph(mask)
        for permutation in PERMS:
            relabeled = A[np.ix_(permutation, permutation)]
            for rule in RULES:
                for horizon in HORIZONS:
                    deviations.append(abs(
                        distinguishability(A, rule, horizon, range(N))
                        - distinguishability(relabeled, rule, horizon, range(N))
                    ))
    print(summary.to_string(index=False))
    print("Relabeling comparisons:", len(deviations))
    print("Maximum relabeling deviation:", max(deviations))
    print("Deviations > 1e-12:", sum(v > 1e-12 for v in deviations))

if __name__ == "__main__":
    main()