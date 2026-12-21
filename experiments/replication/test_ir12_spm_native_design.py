#!/usr/bin/env python3
"""Unit tests for IR1.2 SPM-native design comparison helpers."""
from __future__ import annotations

import hashlib
import math
import tempfile
import unittest
from pathlib import Path

import numpy as np

from compare_ir12_spm_native_design import (
    match_motion_columns,
    match_task_columns,
    matrix_diagnostics,
    read_metadata,
    validate_metadata,
    subspace_comparison,
    compare_motion_columns,
    expected_condition_events,
    verify_motion_source_hash,
)
from ds005684_ir1_2_corrected_design_audit import (
    build_design, dct_drift_basis, convolved_regressor, spm_hrf,
)


class NativeDesignComparatorTests(unittest.TestCase):
    def test_identical_subspaces_have_zero_principal_angle(self):
        rng = np.random.default_rng(42)
        x = rng.normal(size=(120, 8))
        result = subspace_comparison(x, x.copy())
        self.assertEqual(result["rank_python"], 8)
        self.assertEqual(result["rank_spm"], 8)
        self.assertLess(result["max_principal_angle_degrees"], 1e-5)
        self.assertEqual(result["status"], "NUMERICALLY_EQUIVALENT")

    def test_orthogonal_subspaces_have_ninety_degree_angle(self):
        a = np.eye(12)[:, :3]
        b = np.eye(12)[:, 3:6]
        result = subspace_comparison(a, b)
        self.assertAlmostEqual(result["max_principal_angle_degrees"], 90.0, places=6)
        self.assertEqual(result["status"], "REVIEW_REQUIRED")

    def test_rank_mismatch_is_not_silently_accepted(self):
        a = np.eye(10)[:, :4]
        b = np.eye(10)[:, :3]
        result = subspace_comparison(a, b)
        self.assertEqual(result["status"], "RANK_MISMATCH")

    def test_named_task_columns_are_mapped_once(self):
        expected = ["target_Report_color_1", "rating_window_No_Report"]
        names = [
            "Sn(1) target_Report_color_1*bf(1)",
            "Sn(1) rating_window_No_Report*bf(1)",
            "Sn(1) R1*bf(1)",
        ]
        indexes, errors = match_task_columns(names, expected)
        self.assertEqual(indexes, [0, 1])
        self.assertEqual(errors, [])

    def test_spm_motion_columns_are_compared_after_mean_centering(self):
        rng = np.random.default_rng(7)
        source = rng.normal(size=(832, 6)) + np.arange(6)[None, :]
        spm_columns = source - source.mean(axis=0, keepdims=True)
        matched, error = compare_motion_columns(spm_columns, source)
        self.assertTrue(matched)
        self.assertLess(error, 1e-8)

    def test_motion_source_sha256_is_independently_verified(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "rp_run.txt"
            source.write_bytes(b"motion-source\n")
            digest = hashlib.sha256(source.read_bytes()).hexdigest()
            manifest = root / "motion-source-sha256.txt"
            manifest.write_text(f"{digest}  {source.name}\n", encoding="utf-8")
            result = verify_motion_source_hash(manifest, source)
            self.assertTrue(result["verified"])
            self.assertTrue(result["filename_match"])
            source.write_bytes(b"tampered-motion-source\n")
            result = verify_motion_source_hash(manifest, source)
            self.assertFalse(result["verified"])
            self.assertEqual(result["reason"], "sha256_mismatch")

    def test_motion_source_sha256_rejects_malformed_manifest(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "rp_run.txt"
            source.write_bytes(b"motion-source\n")
            manifest = root / "motion-source-sha256.txt"
            manifest.write_text("not-a-sha256  rp_run.txt\n", encoding="utf-8")
            result = verify_motion_source_hash(manifest, source)
            self.assertFalse(result["verified"])
            self.assertEqual(result["reason"], "malformed_hash_manifest")

    def test_motion_columns_are_mapped_in_order(self):
        names = [f"Sn(1) R{k}*bf(1)" for k in range(1, 7)]
        indexes, errors = match_motion_columns(names)
        self.assertEqual(indexes, list(range(6)))
        self.assertEqual(errors, [])

    def test_python_highpass_basis_has_expected_rank(self):
        basis = dct_drift_basis()
        self.assertEqual(basis.shape, (832, 13))
        self.assertEqual(np.linalg.matrix_rank(basis), 13)

    def test_expected_condition_manifest_contains_all_declared_events(self):
        stim = []
        reminder = []
        trials = [(report, color) for report in ("Report", "No_Report") for color in range(1, 10)] * 4
        trials += [("Report" if i % 2 == 0 else "No_Report", (i % 9) + 1) for i in range(9)]
        for i, (report, color) in enumerate(trials):
            stim.append({"onset": str(5.0 + 10.0 * i), "color_type": str(color), "report_type": report})
            reminder.append({"onset": str(13.0 + 10.0 * i), "color_type": str(color), "report_type": report})
        rows = expected_condition_events(stim, reminder)
        self.assertEqual(len(rows), 406)
        self.assertEqual(len({name for name, _, _ in rows}), 42)
        first_target = next(onset for name, onset, _ in rows if name == "target_Report_color_1")
        first_rating = next(onset for name, onset, _ in rows if name == "rating_window_Report")
        first_cue = next(onset for name, onset, _ in rows if name == "pre_stimulus_cue_Report")
        first_fixation = next(onset for name, onset, _ in rows if name == "post_color_fixation")
        initial_reference = next(onset for name, onset, _ in rows if name == "initial_reference_color_9")
        self.assertAlmostEqual(first_target, -25.0)
        self.assertAlmostEqual(first_rating, -23.7)
        self.assertAlmostEqual(first_cue, -26.0)
        self.assertAlmostEqual(first_fixation, -24.7)
        self.assertAlmostEqual(initial_reference, -28.0)

    def test_python_comparator_model_has_42_task_regressors(self):
        stim = []
        reminder = []
        onset = 5.0
        # Four repetitions of each report x colour cell, then nine balanced extras.
        trials = [(report, color) for report in ("Report", "No_Report") for color in range(1, 10)] * 4
        trials += [("Report" if i % 2 == 0 else "No_Report", (i % 9) + 1) for i in range(9)]
        for report, color in trials:
            s = {
                "onset": f"{onset:.3f}", "duration": "0.0",
                "timing_type": "Stim", "color_type": str(color),
                "report_type": report, "score_eval": "1",
            }
            e = dict(s)
            e["onset"] = f"{onset + 8.0:.3f}"
            e["timing_type"] = "Eval"
            stim.append(s)
            reminder.append(e)
            onset += 10.0
        matrix, names, _ = build_design(stim, reminder, 8)
        self.assertEqual(names.index("intercept"), 42)
        self.assertEqual(matrix.shape[1], 42 + 1 + 13)


    def test_matrix_diagnostics_report_singular_values_condition_and_zero_columns(self):
        matrix = np.column_stack([np.arange(1.0, 9.0), np.arange(1.0, 9.0) ** 2, np.zeros(8)])
        result = matrix_diagnostics(matrix)
        self.assertTrue(result["finite"])
        self.assertEqual(result["shape"], [8, 3])
        self.assertEqual(result["zero_or_near_zero_columns"], [2])
        self.assertEqual(len(result["singular_values"]), 2)
        self.assertIsNotNone(result["scaled_condition_number"])

    def test_matrix_diagnostics_block_nonfinite_values(self):
        result = matrix_diagnostics(np.array([[1.0, np.nan], [2.0, 3.0]]))
        self.assertFalse(result["finite"])
        self.assertIsNone(result["rank"])

    def test_metadata_parser_reads_tab_delimited_fields(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "metadata.txt"
            path.write_text("run" + chr(9) + "1" + chr(10) + "T0" + chr(9) + "8" + chr(10), encoding="utf-8")
            self.assertEqual(read_metadata(path), {"run": "1", "T0": "8"})

    def test_model_metadata_gate_accepts_declared_configuration_and_rejects_mismatch(self):
        metadata = {
            "run": "2", "T0": "8", "fmri_t": "16", "TR_seconds": "1.000000000",
            "scans": "832", "high_pass_seconds": "128", "serial_correlation": "AR(1)",
            "motion_columns": "6",
            "motion_transform": "SPM spm_detrend p=0 (column mean-centering)",
            "event_time_origin": "BIDS original run onset; shifted to retained-volume-31 origin",
            "discarded_initial_volumes": "30", "discarded_initial_seconds": "30.000000000",
            "SPM_version": "SPM12", "motion_sha256": "a" * 64,
            "basis": "canonical HRF; derivatives [0 0]",
        }
        source = "design-only repeated mean-EPI placeholder; no GLM estimation permitted"
        self.assertEqual(validate_metadata(metadata, 2, 8, source), [])
        errors = validate_metadata(metadata, 2, 1, source)
        self.assertTrue(any("T0" in error for error in errors))
        errors = validate_metadata(metadata, 2, 8, "unrecognized placeholder")
        self.assertTrue(any("scan_source" in error for error in errors))


    def test_spm_hrf_uses_pinned_spm12_microtime_support_and_normalization(self):
        hrf = spm_hrf(1.0 / 16.0)
        self.assertEqual(hrf.shape, (513,))  # includes the 32-second endpoint
        self.assertAlmostEqual(float(np.sum(hrf)), 1.0, places=13)
        self.assertAlmostEqual(int(np.argmax(hrf)) / 16.0, 5.0, delta=0.1)

    def test_event_convolution_matches_spm12_rounding_and_boxcar_endpoint(self):
        # Includes a half-microtime onset, a half-microtime duration, and an
        # event beginning before retained volume 31. These expose Python's
        # banker's-rounding and endpoint differences from SPM12 r7771.
        events = [(31.03125, 4.71875), (45.0, 0.0), (29.9, 0.5)]
        dt = 1.0 / 16.0
        n_micro = 832 * 16 + 32
        stimulus = np.zeros(n_micro, dtype=float)
        amplitude = 1.0  # mixed-duration input: SPM does not apply event 1/dt scaling
        for onset, duration in events:
            relative_onset = onset - 30.0
            onset_bins = relative_onset / dt
            duration_bins = duration / dt
            ton = (int(np.floor(onset_bins + 0.5)) if onset_bins >= 0
                   else int(np.ceil(onset_bins - 0.5))) + 32
            tof = (int(np.floor(duration_bins + 0.5)) if duration_bins >= 0
                   else int(np.ceil(duration_bins - 0.5))) + ton + 1
            ton, tof = max(ton, 0), max(tof, 0)
            if stimulus.size > ton:
                stimulus[ton] += amplitude
            if stimulus.size > tof:
                stimulus[tof] -= amplitude
        stimulus = np.cumsum(stimulus)

        # Independent direct evaluation of the SPM12 r7771 Gamma mixture.
        t = np.arange(513, dtype=float) * dt
        g6 = np.where(t > 0, t**5 * np.exp(-t) / math.factorial(5), 0.0)
        g16 = np.where(t > 0, t**15 * np.exp(-t) / math.factorial(15), 0.0)
        hrf = g6 - g16 / 6.0
        hrf = hrf / np.sum(hrf)
        expected = np.convolve(stimulus, hrf, mode="full")[:n_micro]
        expected = expected[np.arange(832) * 16 + 8 + 31]

        actual = convolved_regressor(events, microtime_bin=8)
        np.testing.assert_allclose(actual, expected, rtol=1e-12, atol=1e-12)


if __name__ == "__main__":
    unittest.main()
