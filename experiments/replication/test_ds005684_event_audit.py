import importlib.util
import tempfile
import unittest
from pathlib import Path

SPEC = importlib.util.spec_from_file_location(
    "ds005684_event_audit",
    Path(__file__).with_name("ds005684_event_audit.py"),
)
mod = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(mod)


class EventAuditTests(unittest.TestCase):
    def make_file(self, root, rows):
        p = root / "sub-01/ses-01/func/sub-01_ses-01_task-color_run-01_events.tsv"
        p.parent.mkdir(parents=True)
        p.write_text(
            "onset\tduration\tcolor_type\treport_type\ttiming_type\tscore_eval\n"
            + "\n".join(rows) + "\n",
            encoding="utf-8",
        )
        return p

    def test_first_trial_is_retained_but_not_in_behavior_denominator(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            p = self.make_file(root, [
                "1\t0\t1\tReport\tStim\t2",
                "8\t0\t1\tReport\tEval\t2",
                "10\t0\t2\tNo_Report\tStim\t9999",
                "17\t0\t2\tNo_Report\tEval\t9999",
            ])
            summary, issues = mod.audit_file(p, root)
            self.assertEqual(summary["first_trial_omitted"], 1)
            self.assertEqual(summary["behavior_trials_after_first"], 1)
            self.assertEqual(summary["valid_no_report_trials"], 1)
            self.assertFalse(any(x["severity"] == "ERROR" for x in issues))

    def test_9000_and_9999_are_distinct(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            p = self.make_file(root, [
                "1\t0\t1\tReport\tStim\t2",
                "8\t0\t1\tReport\tEval\t2",
                "10\t0\t2\tReport\tStim\t9000",
                "17\t0\t2\tReport\tEval\t9000",
                "20\t0\t3\tNo_Report\tStim\t9999",
                "27\t0\t3\tNo_Report\tEval\t9999",
            ])
            summary, _ = mod.audit_file(p, root)
            self.assertEqual(summary["score_9000"], 1)
            self.assertEqual(summary["score_9999"], 1)
            self.assertEqual(summary["invalid_report_trials"], 1)
            self.assertEqual(summary["valid_no_report_trials"], 1)

    def test_no_report_9000_is_valid_when_no_button_response(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            p = self.make_file(root, [
                "1\\t0\\t1\\tReport\\tStim\\t2",
                "8\\t0\\t1\\tReport\\tEval\\t2",
                "10\\t0\\t2\\tNo_Report\\tStim\\t9000",
                "17\\t0\\t2\\tNo_Report\\tEval\\t9000",
            ])
            summary, issues = mod.audit_file(p, root)
            self.assertEqual(summary["valid_no_report_trials"], 1)
            self.assertEqual(summary["invalid_no_report_trials"], 0)
            self.assertFalse(any(x["severity"] == "ERROR" for x in issues))


if __name__ == "__main__":
    unittest.main()
