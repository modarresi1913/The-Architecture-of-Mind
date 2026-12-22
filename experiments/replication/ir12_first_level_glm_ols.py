#!/usr/bin/env python3
"""Numerical core for the IR1.2 first-level OLS engineering prototype.

This module is deliberately not a confirmatory SPM model. It provides
rank-checked, chunk-friendly OLS and a prespecified target Report-minus-
No_Report contrast for synthetic validation and implementation testing.
Temporal autocorrelation modelling and SPM-equivalence are NOT implemented.
"""
from __future__ import annotations

from dataclasses import dataclass
import numpy as np


@dataclass(frozen=True)
class OLSFit:
    beta: np.ndarray
    residual_variance: np.ndarray
    rank: int
    residual_df: int


def validate_design(X: np.ndarray, expected_rows: int | None = None) -> tuple[np.ndarray, int]:
    X = np.asarray(X, dtype=np.float64)
    if X.ndim != 2 or not np.isfinite(X).all():
        raise ValueError("Design must be a finite two-dimensional matrix")
    if expected_rows is not None and X.shape[0] != expected_rows:
        raise ValueError(f"Design has {X.shape[0]} rows; expected {expected_rows}")
    if X.shape[0] <= X.shape[1]:
        raise ValueError("Design must have more observations than columns")
    singular = np.linalg.svd(X, compute_uv=False)
    tol = max(X.shape) * np.finfo(np.float64).eps * singular[0]
    rank = int(np.count_nonzero(singular > tol))
    if rank != X.shape[1]:
        raise ValueError(f"Rank-deficient design: rank {rank} of {X.shape[1]}")
    return X, rank


def target_report_contrast(column_names: list[str]) -> np.ndarray:
    """Equal-weight mean target-color Report minus No_Report contrast."""
    names = list(column_names)
    report = [i for i, n in enumerate(names) if n.startswith("target_Report_color_")]
    no_report = [i for i, n in enumerate(names) if n.startswith("target_No_Report_color_")]
    if len(report) != 9 or len(no_report) != 9:
        raise ValueError(
            "Expected exactly nine target_Report_color and nine target_No_Report_color columns"
        )
    c = np.zeros(len(names), dtype=np.float64)
    c[report] = 1.0 / 9.0
    c[no_report] = -1.0 / 9.0
    return c


def fit_ols_chunk(X: np.ndarray, Y: np.ndarray) -> OLSFit:
    """Fit OLS for a chunk, Y shaped observations x voxels."""
    X, rank = validate_design(X)
    Y = np.asarray(Y, dtype=np.float64)
    if Y.ndim != 2 or Y.shape[0] != X.shape[0]:
        raise ValueError("Y must be a 2-D observations-by-voxels matrix")
    if not np.isfinite(Y).all():
        raise ValueError("BOLD chunk contains NaN or infinite values")
    beta, _, _, _ = np.linalg.lstsq(X, Y, rcond=None)
    residual = Y - X @ beta
    df = X.shape[0] - rank
    if df <= 0:
        raise ValueError("Non-positive residual degrees of freedom")
    variance = np.sum(residual * residual, axis=0) / df
    return OLSFit(beta=beta, residual_variance=variance, rank=rank, residual_df=df)


def contrast_t_map(X: np.ndarray, fit: OLSFit, contrast: np.ndarray) -> np.ndarray:
    """Return voxelwise t statistics for a single linear contrast."""
    X, _ = validate_design(X)
    c = np.asarray(contrast, dtype=np.float64)
    if c.shape != (X.shape[1],) or not np.isfinite(c).all():
        raise ValueError("Contrast must be a finite vector matching design columns")
    xtx_inv = np.linalg.inv(X.T @ X)
    scale = float(c @ xtx_inv @ c)
    if not np.isfinite(scale) or scale <= 0:
        raise ValueError("Invalid contrast variance scale")
    effect = c @ fit.beta
    se = np.sqrt(np.maximum(fit.residual_variance, 0.0) * scale)
    out = np.full(effect.shape, np.nan, dtype=np.float64)
    valid = se > 0
    out[valid] = effect[valid] / se[valid]
    return out
