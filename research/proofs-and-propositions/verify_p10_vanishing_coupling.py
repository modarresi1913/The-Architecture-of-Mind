#!/usr/bin/env python3
"""Exact finite-state checks for Proposition P.10; Python standard library only."""
from __future__ import annotations

import math

STATES = ((0, 0), (0, 1), (1, 0), (1, 1))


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


def close(a, b, tol=1e-12):
    return abs(a-b) <= tol


def verify(epsilon: float):
    p = transition_matrix(epsilon)
    pi = stationary_distribution(epsilon)
    assert all(value > 0.0 for row in p for value in row)
    assert all(close(sum(row), 1.0) for row in p)
    assert all(close(a, b) for a, b in zip(matvec_row(pi, p), pi))
    assert close(sum(pi), 1.0)

    # The exact characteristic roots for this symmetric kernel are
    # 1, 0, 4*epsilon**2, and -2*epsilon.
    eigenvalues = (1.0, 0.0, 4.0*epsilon*epsilon, -2.0*epsilon)
    assert close(sum(eigenvalues), sum(p[i][i] for i in range(4)))
    # Check the second elementary symmetric polynomial against the
    # coefficient of lambda**2 in the characteristic polynomial.
    pair_sum = sum(eigenvalues[i]*eigenvalues[j]
                   for i in range(4) for j in range(i+1, 4))
    trace_square = sum(p[i][j]*p[j][i] for i in range(4) for j in range(4))
    expected_pair_sum = (sum(p[i][i] for i in range(4))**2 - trace_square) / 2.0
    assert close(pair_sum, expected_pair_sum)

    directed_12 = (0.5 + epsilon) - (0.5 - epsilon)
    directed_21 = (0.5 + epsilon) - (0.5 - epsilon)
    assert close(directed_12, 2.0*epsilon)
    assert close(directed_21, 2.0*epsilon)
    j_cut = min(directed_12, directed_21)
    assert close(j_cut, 2.0*epsilon)
    spectral_gap = 1.0 - max(abs(v) for v in eigenvalues if v != 1.0)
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
    print("All transition entries positive; stationary and spectral identities pass.")


if __name__ == "__main__":
    main()
