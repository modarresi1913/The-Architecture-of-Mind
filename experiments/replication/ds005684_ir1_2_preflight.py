"""Outcome-blind synthetic primitives for the ds005684 IR1.2 preflight.

This module is NOT the IR1.2 neural analysis and reads no participant data.
It provides small deterministic acceptance tests for timing, LSS construction,
run-wise splitting, train-only feature selection/scaling, and synthetic decoding.
"""
from __future__ import annotations

import math
import numpy as np


def canonical_hrf(tr: float = 1.0, duration: float = 32.0) -> np.ndarray:
    """SPM-like double-gamma HRF sampled at TR; peak-normalized."""
    if tr <= 0 or duration <= 0:
        raise ValueError("tr and duration must be positive")
    t = np.arange(0.0, duration, tr, dtype=float)
    def gamma_pdf(x: np.ndarray, shape: int) -> np.ndarray:
        return np.where(
            x > 0,
            np.power(np.maximum(x, 0.0), shape - 1) * np.exp(-x)
            / math.gamma(shape),
            0.0,
        )
    h = gamma_pdf(t, 6) - gamma_pdf(t, 16) / 6.0
    peak = float(np.max(h))
    if not np.isfinite(peak) or peak <= 0:
        raise ValueError("invalid HRF kernel")
    return h / peak


def event_stick(
    onsets: list[float],
    n_volumes: int,
    tr: float,
    duration: float = 0.0,
) -> np.ndarray:
    """Create an event vector on the original run clock.

    duration=0 places one impulse at the nearest acquisition index.
    Positive durations create a sampled boxcar. No discard offset is applied here.
    """
    if n_volumes <= 0 or tr <= 0 or duration < 0:
        raise ValueError("invalid event-vector parameters")
    out = np.zeros(n_volumes, dtype=float)
    for onset in onsets:
        if onset < 0:
            raise ValueError("negative onset")
        if duration == 0:
            idx = int(np.rint(onset / tr))
            if idx < n_volumes:
                out[idx] += 1.0
        else:
            times = np.arange(n_volumes, dtype=float) * tr
            out[(times >= onset) & (times < onset + duration)] += 1.0
    return out


def convolved_event(
    onsets: list[float],
    n_volumes: int,
    tr: float = 1.0,
    duration: float = 0.0,
    discard: int = 30,
    hrf: np.ndarray | None = None,
) -> np.ndarray:
    """Convolve on the full original clock, then discard initial volumes once."""
    if discard < 0 or discard >= n_volumes:
        raise ValueError("discard must be in [0, n_volumes)")
    kernel = canonical_hrf(tr) if hrf is None else np.asarray(hrf, dtype=float)
    if kernel.ndim != 1 or kernel.size == 0:
        raise ValueError("hrf must be a non-empty vector")
    stick = event_stick(onsets, n_volumes, tr, duration)
    full = np.convolve(stick, kernel, mode="full")[:n_volumes]
    return full[discard:]


def lss_design(
    onsets: list[float],
    target_index: int,
    n_volumes: int,
    tr: float = 1.0,
    duration: float = 0.0,
    discard: int = 30,
) -> np.ndarray:
    """LSS design: target event, all other events pooled, intercept, linear drift."""
    if not onsets or target_index < 0 or target_index >= len(onsets):
        raise ValueError("target_index must select an event")
    target = convolved_event(
        [onsets[target_index]], n_volumes, tr, duration, discard
    )
    other_onsets = [x for i, x in enumerate(onsets) if i != target_index]
    other = convolved_event(other_onsets, n_volumes, tr, duration, discard)
    drift = np.linspace(-1.0, 1.0, n_volumes - discard)
    return np.column_stack([target, other, np.ones(n_volumes - discard), drift])


def fit_train_only_mask(x_train: np.ndarray, min_variance: float = 1e-10) -> np.ndarray:
    """Fit a variance mask on training rows only."""
    x = np.asarray(x_train, dtype=float)
    if x.ndim != 2 or x.shape[0] < 2:
        raise ValueError("x_train must be 2-D with at least two rows")
    if min_variance < 0:
        raise ValueError("min_variance must be nonnegative")
    return np.var(x, axis=0, ddof=1) > min_variance


def fit_train_only_standardizer(x_train: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Return training-only mean and scale; zero scales are replaced by one."""
    x = np.asarray(x_train, dtype=float)
    if x.ndim != 2 or x.shape[0] < 2:
        raise ValueError("x_train must be 2-D with at least two rows")
    mean = x.mean(axis=0)
    scale = x.std(axis=0, ddof=0)
    scale[scale == 0] = 1.0
    return mean, scale


def apply_standardizer(x: np.ndarray, mean: np.ndarray, scale: np.ndarray) -> np.ndarray:
    x = np.asarray(x, dtype=float)
    if x.ndim != 2 or mean.shape != (x.shape[1],) or scale.shape != mean.shape:
        raise ValueError("incompatible standardizer shapes")
    return (x - mean) / scale


def run_split(run_ids: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Return indices for the fixed 1/2 -> 3/4 split; reject missing/overlap."""
    runs = np.asarray(run_ids)
    train = np.flatnonzero(np.isin(runs, [1, 2]))
    test = np.flatnonzero(np.isin(runs, [3, 4]))
    if not train.size or not test.size:
        raise ValueError("both train runs (1,2) and test runs (3,4) are required")
    if np.intersect1d(runs[train], runs[test]).size:
        raise AssertionError("run leakage")
    return train, test


def nearest_centroid_predict(
    x_train: np.ndarray, y_train: np.ndarray, x_test: np.ndarray
) -> np.ndarray:
    """Deterministic synthetic decoder with training-only standardization."""
    mean, scale = fit_train_only_standardizer(x_train)
    a = apply_standardizer(x_train, mean, scale)
    b = apply_standardizer(x_test, mean, scale)
    classes = np.unique(y_train)
    centers = np.vstack([a[y_train == c].mean(axis=0) for c in classes])
    distances = ((b[:, None, :] - centers[None, :, :]) ** 2).mean(axis=2)
    return classes[np.argmin(distances, axis=1)]
