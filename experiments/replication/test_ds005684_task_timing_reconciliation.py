import tempfile
import unittest
from pathlib import Path

from ds005684_task_timing_reconciliation import audit_run


def write_events(path: Path, offset: float = 7.3, mismatch: bool = False, duration: str = "0", late_index=None):
    with path.open("w", encoding="utf-8") as f:
        f.write("onset\tduration\tcolor_type\treport_type\ttiming_type\tscore_eval\n")
        for i in range(81):
            onset = 35.0 + i * 10.0
            report = "Report" if i % 2 else "No_Report"
            score = "2" if report == "Report" else "9999"
            color = str((i % 9) + 1)
            f.write(f"{onset:.3f}\t{duration}\t{color}\t{report}\tStim\t{score}\n")
            eval_report = ("Report" if report == "No_Report" else "No_Report") if mismatch and i == 1 else report
            pair_offset = offset + (1.024514 if late_index == i else 0.0)
            f.write(f"{onset + pair_offset:.3f}\t{duration}\t{color}\t{eval_report}\tEval\t{score}\n")


class TaskTimingReconciliationTests(unittest.TestCase):
    def test_reminder_offset_passes(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "events.tsv"
            write_events(p, offset=7.3)
            result = audit_run(p, "sub-01", "01")
            self.assertEqual(result["status"], "PASS")
            self.assertEqual(result["paired_trials"], 81)
            self.assertAlmostEqual(result["stim_to_eval_offsets"]["median_seconds"], 7.3)

    def test_delayed_reminder_is_flagged_but_retained(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "events.tsv"
            write_events(p, offset=7.3, late_index=27)
            result = audit_run(p, "sub-15", "03")
            self.assertEqual(result["status"], "PASS")
            self.assertEqual(result["delayed_reminder_events"], 1)
            self.assertEqual(result["nominal_reminder_events"], 80)

    def test_rating_screen_offset_is_not_mistaken_for_reminder(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "events.tsv"
            write_events(p, offset=1.3)
            result = audit_run(p, "sub-01", "01")
            self.assertEqual(result["status"], "BLOCKED")
            self.assertTrue(any("reminder_offset_outside" in x for x in result["errors"]))

    def test_pair_metadata_mismatch_blocks(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "events.tsv"
            write_events(p, offset=7.3, mismatch=True)
            result = audit_run(p, "sub-01", "01")
            self.assertEqual(result["status"], "BLOCKED")
            self.assertGreater(result["pair_metadata_mismatches"], 0)

    def test_nonzero_bids_duration_is_reported(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "events.tsv"
            write_events(p, offset=7.3, duration="0.3")
            result = audit_run(p, "sub-01", "01")
            self.assertEqual(result["status"], "BLOCKED")
            self.assertEqual(result["nonzero_event_durations"], 162)


if __name__ == "__main__":
    unittest.main()
