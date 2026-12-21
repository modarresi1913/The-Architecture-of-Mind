#!/usr/bin/env python3
"""Outcome-blind corrected event-design screen for ds005684 IR1.2.

The BIDS Eval event is modelled as the post-evaluation reminder, not the
rating-screen onset. The rating period is reconstructed as a variable-duration
boxcar from Stim+1.3 s to Eval-2.0 s. This is a design feasibility screen only:
it does not load NIfTI data, motion parameters, or neural outcomes.
"""
from __future__ import annotations

import argparse
import csv
import json
import math
from pathlib import Path

import numpy as np

SNAPSHOT = "87ac231ed1d282d5e1e5d1bd7d210e65ae1152a0"
DOI = "doi:10.18112/openneuro.ds005684.v1.0.1"
N_SUBJECTS = 35
N_RUNS = 4
TR = 1.0
N_VOLUMES = 862
DISCARD = 30
N_SCANS = N_VOLUMES - DISCARD
OVERSAMPLING = 16
MICROTIME_BINS = (1, 8)
HIGH_PASS_SECONDS = 128.0
N_COLORS = 9


def spm_hrf(dt: float, length: float = 32.0) -> np.ndarray:
    """Canonical SPM12 HRF sampled on SPM's microtime grid.

    SPM12 r7771 calls spm_hrf(RT=dt, T=16): it evaluates the two Gamma
    densities on the finer dt/16 grid, samples every 16th point through
    32 seconds (inclusive), and normalizes the sampled kernel by its sum.
    Evaluating the equivalent Gamma densities directly at those sample times
    avoids changing the kernel's discrete support or endpoint.
    """
    n = int(math.floor(length / dt))
    t = np.arange(n + 1, dtype=float) * dt
    g6 = np.where(t > 0, t**5 * np.exp(-t) / math.factorial(5), 0.0)
    g16 = np.where(t > 0, t**15 * np.exp(-t) / math.factorial(15), 0.0)
    h = g6 - g16 / 6.0
    total = float(np.sum(h))
    if not math.isfinite(total) or total <= 0:
        raise ValueError("Invalid canonical HRF")
    return h / total


def _matlab_round(value: float) -> int:
    """MATLAB round semantics (half away from zero), unlike Python round."""
    return int(math.floor(value + 0.5)) if value >= 0 else int(math.ceil(value - 0.5))


def convolved_regressor(events: list[tuple[float, float]], microtime_bin: int) -> np.ndarray:
    """Reproduce SPM12 r7771's spm_get_ons -> spm_Volterra sampling path.

    BIDS onsets use original-volume-1 time. SPM scan 1 is volume 31, so the
    30-second prefix is removed before constructing the microtime stimulus.
    The 32-bin leading offset, separate rounding of onset and duration,
    duration endpoint (+1), and acquisition-time sample index follow the
    pinned SPM12 source. The event-model implementation remains independent
    Python code, but is no longer merely an approximate SPM convolution.
    """
    dt = TR / OVERSAMPLING
    n_micro = N_SCANS * OVERSAMPLING + 32
    stimulus = np.zeros(n_micro, dtype=float)
    all_zero_duration = all(float(duration) == 0.0 for _, duration in events)
    amplitude = 1.0 / dt if all_zero_duration else 1.0

    for onset, duration in events:
        onset_rel = float(onset) - DISCARD
        duration = float(duration)
        ton = _matlab_round(onset_rel / dt) + 32
        tof = _matlab_round(duration / dt) + ton + 1
        # spm_get_ons clamps both indices to MATLAB index 1.
        ton = max(ton, 0)
        tof = max(tof, 0)
        if stimulus.size > ton:
            stimulus[ton] += amplitude
        if stimulus.size > tof:
            stimulus[tof] -= amplitude

    stimulus = np.cumsum(stimulus)
    conv = np.convolve(stimulus, spm_hrf(dt), mode="full")[:n_micro]
    # MATLAB: X((0:(k-1))*fMRI_T + fMRI_T0 + 32, :)
    sample_idx = np.arange(N_SCANS) * OVERSAMPLING + microtime_bin + 31
    return conv[sample_idx]


def dct_drift_basis() -> np.ndarray:
    n_basis = int(math.floor(2.0 * N_SCANS * TR / HIGH_PASS_SECONDS))
    t = np.arange(N_SCANS, dtype=float)
    if n_basis <= 0:
        return np.empty((N_SCANS, 0), dtype=float)
    return np.column_stack([
        np.cos(np.pi * (t + 0.5) * k / N_SCANS)
        for k in range(1, n_basis + 1)
    ])


def pair_events(rows: list[dict[str, str]], path: str) -> tuple[list[dict], list[dict]]:
    stim = [r for r in rows if r.get("timing_type") == "Stim"]
    reminder = [r for r in rows if r.get("timing_type") == "Eval"]
    if len(stim) != 81 or len(reminder) != 81 or len(rows) != 162:
        raise ValueError(f"{path}: expected 81 Stim + 81 Eval rows")
    for i, (s, e) in enumerate(zip(stim, reminder), start=1):
        for field in ("color_type", "report_type", "score_eval"):
            if s.get(field) != e.get(field):
                raise ValueError(f"{path}: pair {i} {field} mismatch")
        if float(s["duration"]) != 0.0 or float(e["duration"]) != 0.0:
            raise ValueError(f"{path}: nonzero BIDS event duration")
        if s["report_type"] not in ("Report", "No_Report"):
            raise ValueError(f"{path}: unknown report_type {s['report_type']}")
        color = int(float(s["color_type"]))
        if color < 1 or color > N_COLORS:
            raise ValueError(f"{path}: invalid color_type {s['color_type']}")
    return stim, reminder


def build_design(stim: list[dict[str, str]], reminder: list[dict[str, str]], microtime_bin: int) -> tuple[np.ndarray, list[str], dict]:
    columns: list[np.ndarray] = []
    names: list[str] = []
    durations = []
    conditions = ("Report", "No_Report")

    # Target-color impulses, 9 colors x 2 report conditions.
    for condition in conditions:
        for color in range(1, N_COLORS + 1):
            events = [
                (float(s["onset"]), 0.0)
                for s in stim
                if s["report_type"] == condition and int(float(s["color_type"])) == color
            ]
            if not events:
                raise ValueError(f"Missing target events: {condition}, color {color}")
            columns.append(convolved_regressor(events, microtime_bin))
            names.append(f"target_{condition}_color_{color}")

    # Reminder-color impulses. BIDS timing_type=Eval is the after-evaluation reminder.
    for condition in conditions:
        for color in range(1, N_COLORS + 1):
            events = [
                (float(e["onset"]), 0.0)
                for e in reminder
                if e["report_type"] == condition and int(float(e["color_type"])) == color
            ]
            if not events:
                raise ValueError(f"Missing reminder events: {condition}, color {color}")
            columns.append(convolved_regressor(events, microtime_bin))
            names.append(f"reminder_{condition}_color_{color}")

    # Rating/Judge window: inferred onset Stim+1.3 s; inferred end Eval-2.0 s.
    # This absorbs screen/decision/motor activity; exact click-onset is unavailable.
    judge_events_by_condition = {c: [] for c in conditions}
    cue_events_by_condition = {c: [] for c in conditions}
    post_fix_events = []
    for s, e in zip(stim, reminder):
        stim_onset = float(s["onset"])
        reminder_onset = float(e["onset"])
        judge_duration = reminder_onset - stim_onset - 3.3
        if not (3.7 <= judge_duration <= 5.2):
            raise ValueError(f"Implausible inferred rating duration {judge_duration:.6f}s")
        durations.append(judge_duration)
        condition = s["report_type"]
        judge_events_by_condition[condition].append((stim_onset + 1.3, judge_duration))
        cue_events_by_condition[condition].append((stim_onset - 1.0, 1.0))
        post_fix_events.append((stim_onset + 0.3, 1.0))

    for condition in conditions:
        columns.append(convolved_regressor(judge_events_by_condition[condition], microtime_bin))
        names.append(f"rating_window_{condition}")
    for condition in conditions:
        columns.append(convolved_regressor(cue_events_by_condition[condition], microtime_bin))
        names.append(f"pre_stimulus_cue_{condition}")

    columns.append(convolved_regressor(post_fix_events, microtime_bin))
    names.append("post_color_fixation")

    # Trial 1 is the unscored reference color (color 9, no-report), omitted from BIDS.
    # It occurs 3 s before the first scored BIDS Stim in the pinned task schedule.
    reference_event = [(float(stim[0]["onset"]) - 3.0, 0.3)]
    columns.append(convolved_regressor(reference_event, microtime_bin))
    names.append("initial_reference_color_9")

    columns.append(np.ones(N_SCANS, dtype=float))
    names.append("intercept")
    drift = dct_drift_basis()
    for i in range(drift.shape[1]):
        columns.append(drift[:, i])
        names.append(f"dct_highpass_{i+1}")

    X = np.column_stack(columns)
    norms = np.linalg.norm(X, axis=0)
    zero_columns = [names[i] for i, n in enumerate(norms) if n <= 1e-12]
    Xn = X.copy()
    nonzero = norms > 1e-12
    Xn[:, nonzero] /= norms[nonzero]
    if zero_columns:
        return X, names, {
            "rank": int(np.linalg.matrix_rank(Xn)),
            "n_columns": int(X.shape[1]),
            "condition_number": float("inf"),
            "zero_columns": zero_columns,
            "judge_duration_min": min(durations),
            "judge_duration_max": max(durations),
            "judge_duration_median": float(np.median(durations)),
        }
    singular = np.linalg.svd(Xn, compute_uv=False)
    tol = max(Xn.shape) * np.finfo(float).eps * singular[0]
    rank = int(np.sum(singular > tol))
    cond = float(singular[0] / singular[-1]) if singular[-1] > tol else float("inf")
    return X, names, {
        "rank": rank,
        "n_columns": int(X.shape[1]),
        "condition_number": cond,
        "zero_columns": [],
        "judge_duration_min": min(durations),
        "judge_duration_max": max(durations),
        "judge_duration_median": float(np.median(durations)),
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dataset-root", required=True, type=Path)
    ap.add_argument("--output-dir", required=True, type=Path)
    args = ap.parse_args()
    metadata = json.loads((args.dataset_root / "dataset_description.json").read_text())
    if metadata.get("DatasetDOI") != DOI or metadata.get("BIDSVersion") != "1.9.0":
        raise SystemExit("Pinned dataset identity mismatch")

    out_rows = []
    for subject in range(1, N_SUBJECTS + 1):
        sub = f"sub-{subject:02d}"
        for run in range(1, N_RUNS + 1):
            ses = f"ses-{run:02d}"
            rel = Path(sub) / ses / "func" / f"{sub}_{ses}_task-color_run-{run:02d}_events.tsv"
            rows = list(csv.DictReader((args.dataset_root / rel).open(encoding="utf-8"), delimiter="\t"))
            stim, reminder = pair_events(rows, rel.as_posix())
            for microtime_bin in MICROTIME_BINS:
                _, names, metrics = build_design(stim, reminder, microtime_bin)
                out_rows.append({
                    "subject": sub,
                    "run": run,
                    "microtime_bin": microtime_bin,
                    "rank": metrics["rank"],
                    "n_columns": metrics["n_columns"],
                    "full_rank": metrics["rank"] == metrics["n_columns"],
                    "condition_number": metrics["condition_number"],
                    "zero_columns": ";".join(metrics["zero_columns"]),
                    "judge_duration_min_s": metrics["judge_duration_min"],
                    "judge_duration_median_s": metrics["judge_duration_median"],
                    "judge_duration_max_s": metrics["judge_duration_max"],
                    "design_columns": ";".join(names),
                })

    args.output_dir.mkdir(parents=True, exist_ok=True)
    csv_path = args.output_dir / "corrected-event-design-per-run.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(out_rows[0]))
        writer.writeheader()
        writer.writerows(out_rows)
    rank_failures = [x for x in out_rows if not x["full_rank"]]
    finite = [float(x["condition_number"]) for x in out_rows if math.isfinite(float(x["condition_number"]))]
    summary = {
        "status": "PASS_SCREEN" if not rank_failures else "BLOCKED_RANK_DEFICIENCY",
        "dataset_snapshot_commit": SNAPSHOT,
        "runs": N_SUBJECTS * N_RUNS,
        "designs_evaluated": len(out_rows),
        "microtime_bins": list(MICROTIME_BINS),
        "microtime_resolution_seconds": TR / OVERSAMPLING,
        "scans_per_run_after_single_discard": N_SCANS,
        "columns_per_design": out_rows[0]["n_columns"],
        "rank_failures": len(rank_failures),
        "condition_number_min": min(finite) if finite else None,
        "condition_number_median": float(np.median(finite)) if finite else None,
        "condition_number_p95": float(np.percentile(finite, 95)) if finite else None,
        "condition_number_max": max(finite) if finite else None,
        "event_model": {
            "target_color": "BIDS Stim impulse, 18 condition x color regressors",
            "reminder_color": "BIDS Eval impulse at observed reminder onset, 18 condition x color regressors",
            "rating_window": "condition-specific boxcar from Stim+1.3 s to Eval-2.0 s; duration inferred per trial",
            "cue": "condition-specific 1-s boxcar from Stim-1.0 s",
            "post_color_fixation": "common 1-s boxcar from Stim+0.3 s",
            "initial_reference": "inferred color-9 impulse 3 s before first BIDS Stim",
            "motion": "six realignment parameters not included in this event-only screen; add after preprocessing",
            "response_selection": "exact click onset unavailable; absorbed into the rating-window boxcar",
            "drift": "128-s high-pass DCT basis plus intercept",
        },
        "warning": "Outcome-blind event-design feasibility screen only. It is not a fitted BOLD model, not a frozen preregistration, and not evidence for consciousness.",
        "rank_failure_examples": rank_failures[:20],
    }
    (args.output_dir / "corrected-event-design-summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))
    return 0 if not rank_failures else 2


if __name__ == "__main__":
    raise SystemExit(main())
