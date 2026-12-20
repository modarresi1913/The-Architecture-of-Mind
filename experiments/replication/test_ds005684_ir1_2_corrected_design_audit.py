import unittest

from ds005684_ir1_2_corrected_design_audit import (
    N_SCANS,
    build_design,
    convolved_regressor,
)


def synthetic_events():
    stim = []
    reminder = []
    for i in range(81):
        onset = 35.0 + i * 10.0
        condition = "Report" if i % 2 else "No_Report"
        color = str((i % 9) + 1)
        score = "2" if condition == "Report" else "9999"
        stim.append({
            "onset": f"{onset:.6f}",
            "duration": "0",
            "color_type": color,
            "report_type": condition,
            "timing_type": "Stim",
            "score_eval": score,
        })
        offset = 8.324514 if i == 27 else 7.3
        reminder.append({
            "onset": f"{onset + offset:.6f}",
            "duration": "0",
            "color_type": color,
            "report_type": condition,
            "timing_type": "Eval",
            "score_eval": score,
        })
    return stim, reminder


class CorrectedDesignAuditTests(unittest.TestCase):
    def test_microtime_regressor_has_expected_scan_count(self):
        x = convolved_regressor([(35.0, 0.0)], microtime_bin=1)
        self.assertEqual(len(x), N_SCANS)
        self.assertTrue(all(map(lambda v: v == v, x)))

    def test_delayed_reminder_extends_inferred_judge_window(self):
        stim, reminder = synthetic_events()
        _, _, metrics = build_design(stim, reminder, microtime_bin=1)
        self.assertAlmostEqual(metrics["judge_duration_min"], 4.0, places=5)
        self.assertAlmostEqual(metrics["judge_duration_max"], 5.024514, places=5)

    def test_corrected_design_is_full_rank_for_balanced_synthetic_run(self):
        stim, reminder = synthetic_events()
        X, names, metrics = build_design(stim, reminder, microtime_bin=1)
        self.assertEqual(X.shape[0], N_SCANS)
        self.assertEqual(X.shape[1], 56)
        self.assertEqual(len(names), 56)
        self.assertEqual(metrics["rank"], metrics["n_columns"])
        self.assertTrue(metrics["condition_number"] > 0)

    def test_slice_sampling_bins_produce_distinct_designs(self):
        stim, reminder = synthetic_events()
        X1, _, _ = build_design(stim, reminder, microtime_bin=1)
        X8, _, _ = build_design(stim, reminder, microtime_bin=8)
        self.assertEqual(X1.shape, X8.shape)
        self.assertFalse((X1 == X8).all())


if __name__ == "__main__":
    unittest.main()
