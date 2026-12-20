#!/usr/bin/env python3
"""Outcome-blind event/design audit for OpenNeuro ds005684 v1.0.1.

Reads only the 140 public BIDS events.tsv files. It does not load NIfTI data,
participant outcomes, decoding scores, or any neural result. The LSS design
condition numbers are a *candidate impulse-HRF screening diagnostic*, not a
validated final model or proof of estimability under the final IR1.2 pipeline.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
from pathlib import Path

import numpy as np

EXPECTED_SNAPSHOT = "87ac231ed1d282d5e1e5d1bd7d210e65ae1152a0"
N_SUBJECTS = 35
N_RUNS = 4
N_VOLUMES = 862
TR = 1.0
DISCARD = 30
N_RETAINED = N_VOLUMES - DISCARD


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def hrf_kernel() -> np.ndarray:
    t = np.arange(32, dtype=float)
    g6 = np.where(t > 0, np.power(t, 5) * np.exp(-t) / math.factorial(5), 0.0)
    g16 = np.where(t > 0, np.power(t, 15) * np.exp(-t) / math.factorial(15), 0.0)
    h = g6 - g16 / 6.0
    return h / np.max(h)


HRF = hrf_kernel()


def convolved_impulses(onsets: list[float]) -> np.ndarray:
    """Candidate TR-grid impulse model; round event times to nearest TR.

    Event TSV duration=0 is respected. Fractional-TR microtime modelling is
    intentionally not assumed; this is a screening approximation to be
    replaced or justified in the final preregistered design.
    """
    stick = np.zeros(N_VOLUMES, dtype=float)
    for onset in onsets:
        idx = int(np.rint(float(onset) / TR))
        if 0 <= idx < N_VOLUMES:
            stick[idx] += 1.0
    full = np.convolve(stick, HRF, mode="full")[:N_VOLUMES]
    return full[DISCARD:]


def design_metrics(onsets: list[float], condition: str) -> list[float]:
    own = [float(x[0]) for x in onsets if x[1] == condition]
    other = [float(x[0]) for x in onsets if x[1] != condition]
    other_reg = convolved_impulses(other)
    drift = np.linspace(-1.0, 1.0, N_RETAINED)
    values: list[float] = []
    for j, onset in enumerate(own):
        target = convolved_impulses([onset])
        same_other = convolved_impulses(own[:j] + own[j + 1 :])
        X = np.column_stack(
            [target, same_other, other_reg, np.ones(N_RETAINED), drift]
        )
        norms = np.linalg.norm(X, axis=0)
        if np.any(norms == 0):
            values.append(float("inf"))
            continue
        Xn = X / norms
        eig = np.linalg.eigvalsh(Xn.T @ Xn)
        if eig[0] <= 1e-10 * eig[-1]:
            values.append(float("inf"))
        else:
            values.append(float(np.sqrt(eig[-1] / eig[0])))
    return values


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dataset-root", type=Path, required=True)
    ap.add_argument("--output-dir", type=Path, required=True)
    ap.add_argument("--snapshot", default=EXPECTED_SNAPSHOT)
    args = ap.parse_args()
    if args.snapshot != EXPECTED_SNAPSHOT:
        raise SystemExit(f"snapshot mismatch: expected {EXPECTED_SNAPSHOT}")

    rows_out: list[dict[str, object]] = []
    totals = {
        "files": 0, "rows": 0, "stim": 0, "eval": 0,
        "report_stim": 0, "no_report_stim": 0, "rank_fail": 0,
        "lss_candidate_fits": 0,
    }
    durations: set[str] = set()
    hashes: list[tuple[str, str]] = []

    for subject in range(1, N_SUBJECTS + 1):
        sub = f"sub-{subject:02d}"
        for run in range(1, N_RUNS + 1):
            ses = f"ses-{run:02d}"
            rel = Path(sub) / ses / "func" / f"{sub}_{ses}_task-color_run-{run:02d}_events.tsv"
            path = args.dataset_root / rel
            if not path.is_file():
                raise SystemExit(f"missing expected event file: {rel}")
            file_rows = read_tsv(path)
            required = {"onset", "duration", "color_type", "report_type", "timing_type", "score_eval"}
            if not file_rows or not required.issubset(file_rows[0]):
                raise SystemExit(f"missing columns in {rel}")
            stim = [r for r in file_rows if r["timing_type"] == "Stim"]
            ev = [r for r in file_rows if r["timing_type"] == "Eval"]
            report = [r for r in stim if r["report_type"] == "Report"]
            no_report = [r for r in stim if r["report_type"] == "No_Report"]
            if len(file_rows) != 162 or len(stim) != 81 or len(ev) != 81:
                raise SystemExit(f"unexpected row/event counts in {rel}")
            if len(report) + len(no_report) != 81:
                raise SystemExit(f"unrecognized report_type in {rel}")
            durations.update(r["duration"] for r in stim)
            if any(float(r["duration"]) != 0.0 for r in stim):
                raise SystemExit(f"nonzero Stim duration in {rel}; requires review")
            onsets = [(float(r["onset"]), r["report_type"]) for r in stim]
            if any(onsets[i][0] >= onsets[i + 1][0] for i in range(len(onsets) - 1)):
                raise SystemExit(f"non-increasing Stim onset order in {rel}")
            design_numbers = design_metrics(onsets, "Report") + design_metrics(onsets, "No_Report")
            finite = [x for x in design_numbers if math.isfinite(x)]
            rank_fail = len(design_numbers) - len(finite)
            totals["files"] += 1
            totals["rows"] += len(file_rows)
            totals["stim"] += len(stim)
            totals["eval"] += len(ev)
            totals["report_stim"] += len(report)
            totals["no_report_stim"] += len(no_report)
            totals["rank_fail"] += rank_fail
            totals["lss_candidate_fits"] += len(design_numbers)
            digest = sha256(path)
            hashes.append((rel.as_posix(), digest))
            rows_out.append({
                "path": rel.as_posix(),
                "sha256": digest,
                "rows": len(file_rows),
                "stim": len(stim),
                "eval": len(ev),
                "report_stim": len(report),
                "no_report_stim": len(no_report),
                "stim_duration_values": ";".join(sorted({r["duration"] for r in stim})),
                "stim_onset_min_s": min(x[0] for x in onsets),
                "stim_onset_max_s": max(x[0] for x in onsets),
                "candidate_lss_fits": len(design_numbers),
                "candidate_lss_rank_failures": rank_fail,
                "candidate_lss_condition_number_max": max(design_numbers),
                "candidate_lss_condition_number_p95": float(np.percentile(design_numbers, 95)),
            })

    if totals["files"] != 140 or totals["rows"] != 22680 or totals["stim"] != 11340 or totals["eval"] != 11340:
        raise SystemExit(f"aggregate event counts failed: {totals}")
    if totals["report_stim"] != 5670 or totals["no_report_stim"] != 5670:
        raise SystemExit(f"condition totals failed: {totals}")
    if durations != {"0"}:
        raise SystemExit(f"unexpected Stim duration set: {sorted(durations)}")

    args.output_dir.mkdir(parents=True, exist_ok=True)
    csv_path = args.output_dir / "event-design-per-run.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows_out[0]))
        writer.writeheader()
        writer.writerows(rows_out)
    manifest_path = args.output_dir / "event-design-sha256.txt"
    manifest_path.write_text("".join(f"{digest}  {path}\n" for path, digest in hashes), encoding="utf-8")
    summary = {
        "status": "COMPLETED_OUTCOME_BLIND_EVENT_AND_CANDIDATE_DESIGN_SCREEN",
        "dataset_snapshot_commit": args.snapshot,
        "dataset_root": str(args.dataset_root),
        "tr_seconds": TR,
        "volumes_per_run": N_VOLUMES,
        "discarded_volumes_once": DISCARD,
        "retained_volumes": N_RETAINED,
        "stim_duration_values_in_all_140_files": sorted(durations),
        **totals,
        "candidate_design": {
            "hrf": "SPM-like double-gamma sampled at TR=1s, normalized to peak 1",
            "event_model": "impulse at nearest TR index from event onset; TSV Stim duration is 0",
            "columns_per_target": ["target Stim", "other same-condition Stim pooled", "opposite-condition Stim pooled", "intercept", "linear drift"],
            "condition_number": "square root of max/min eigenvalue of column-normalized Gram matrix",
            "warning": "Screening diagnostic only; not a validated final LSS model, not fractional-TR microtime modelling, not BOLD analysis, and not evidence of neural signal.",
        },
        "candidate_lss_condition_number_max": max(float(r["candidate_lss_condition_number_max"]) for r in rows_out),
        "candidate_lss_condition_number_median_run_max": float(np.median([float(r["candidate_lss_condition_number_max"]) for r in rows_out])),
        "candidate_lss_rank_failures": totals["rank_fail"],
        "outputs": ["event-design-per-run.csv", "event-design-sha256.txt"],
    }
    (args.output_dir / "event-design-summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
