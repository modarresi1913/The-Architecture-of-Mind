#!/usr/bin/env python3
"""Unit tests for IR1.2 SPM-native design comparison helpers."""
from __future__ import annotations

import hashlib
import tempfile
import unittest
from pathlib import Path

import numpy as np

from compare_ir12_spm_native_design import (
    match_motion_columns,
    match_task_columns,
    subspace_comparison,
    compare_motion_columns,
    expected_condition_events,
    verify_motion_source_hash,
)
from ds005684_ir1_2_corrected_design_audit import build_design, dct_drift_basis


class NativeDesignComparatorTests(unittest.TestCase):
    def test_identical_subspaces_have_zero_principal_angle(self):
        rng = np.random.default_rng(42)
        x = rng.normal(size=(120, 8))
        result = subspace_comparison(x, x.copy())
        self.assertEqual(result["rank_python"], 8)
        self.assertEqual(result["rank_spm"], 8)
        self.assertLess(result["max_principal_angle_degrees"], 1e-5)

    def test_orthogonal_subspaces_have_ninety_degree_angle(self):
        a = np.eye(12)[:, :3]
        b = np.eye(12)[:, 3:6]
        result = subspace_comparison(a, b)
        self.assertAlmostEqual(result["max_principal_angle_degrees"], 90.0, places=6)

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


if __name__ == "__main__":
    unittest.main()
