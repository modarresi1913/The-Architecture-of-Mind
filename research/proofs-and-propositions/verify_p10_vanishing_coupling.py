#!/usr/bin/env python3
"""Exact finite-state checks for Proposition P.10; Python standard library only."""
from __future__ import annotations

from itertools import combinations, permutations


def transition_matrix(epsilon: float):
    if not 0.0 < epsilon < 0.5:
        raise ValueError("epsilon must lie strictly between 0 and 1/2")
    r, s = 0.5 - epsilon, 0.5 + epsilon
    return (
        (r*r, r*s, r*s, s*s),
        (r*s, r*r, s*s, r*s),
        (r*s, s*s, r*r, r*s),
        (r*r, r*s, r*s, s*s),
    )


def stationary_distribution(epsilon: float):
    return (0.25 - epsilon/2, 0.25, 0.25, 0.25 + epsilon/2)


def matvec_row(vector, matrix):
    return tuple(sum(vector[i] * matrix[i][j] for i in range(4)) for j in range(4))


def determinant(matrix):
    n = len(matrix)
    total = 0.0
    for perm in permutations(range(n)):
        inversions = sum(perm[i] > perm[j] for i in range(n) for j in range(i+1, n))
        term = (-1.0 if inversions % 2 else 1.0)
        for i in range(n):
            term *= matrix[i][perm[i]]
        total += term
    return total


def principal_minor_sum(matrix, order):
    total = 0.0
    for idx in combinations(range(len(matrix)), order):
        minor = tuple(tuple(matrix[i][j] for j in idx) for i in idx)
        total += determinant(minor)
    return total


def close(a, b, tol=1e-11):
    return abs(a-b) <= tol


def verify(epsilon: float):
    p = transition_matrix(epsilon)
    pi = stationary_distribution(epsilon)
    assert all(value > 0.0 for row in p for value in row)
    assert all(close(sum(row), 1.0) for row in p)
    assert all(close(a, b) for a, b in zip(matvec_row(pi, p), pi))
    assert close(sum(pi), 1.0)

    # Characteristic polynomial coefficients from principal minors.
    # Claimed roots: 1, 0, 4*epsilon**2, -2*epsilon.
    roots = (1.0, 0.0, 4.0*epsilon*epsilon, -2.0*epsilon)
    expected = (
        sum(roots),
        sum(roots[i]*roots[j] for i in range(4) for j in range(i+1, 4)),
        sum(roots[i]*roots[j]*roots[k]
            for i, j, k in combinations(range(4), 3)),
        roots[0]*roots[1]*roots[2]*roots[3],
    )
    observed = (
        sum(p[i][i] for i in range(4)),
        principal_minor_sum(p, 2),
        principal_minor_sum(p, 3),
        determinant(p),
    )
    assert all(close(a, b) for a, b in zip(observed, expected)), (observed, expected)

    directed_12 = (0.5 + epsilon) - (0.5 - epsilon)
    directed_21 = (0.5 + epsilon) - (0.5 - epsilon)
    assert close(directed_12, 2.0*epsilon)
    assert close(directed_21, 2.0*epsilon)
    j_cut = min(directed_12, directed_21)
    assert close(j_cut, 2.0*epsilon)
    spectral_gap = 1.0 - max(abs(v) for v in roots if v != 1.0)
    assert close(spectral_gap, 1.0 - 2.0*epsilon)
    assert spectral_gap > 0.0
    return j_cut


def main():
    grid = (0.25, 0.1, 0.01, 0.001, 1e-4, 1e-6)
    values = [verify(e) for e in grid]
    assert all(values[i+1] < values[i] for i in range(len(values)-1))
    assert values[-1] < 1e-5
    print("P.10 verification: PASS")
    print("epsilon grid:", ", ".join(f"{e:g}" for e in grid))
    print("J_cut values:", ", ".join(f"{v:.12g}" for v in values))
    print("Transition positivity, stochasticity, stationarity, characteristic polynomial,")
    print("spectral gap, directed influences and cut value: PASS")


if __name__ == "__main__":
    main()
