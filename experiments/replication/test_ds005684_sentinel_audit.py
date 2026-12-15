#!/usr/bin/env python3
"""Unit tests for ds005684_sentinel_audit.py."""
import pytest
import csv
import io
import tempfile
from pathlib import Path
from unittest.mock import patch

# Import the module
import sys
sys.path.insert(0, str(Path(__file__).parent))
from ds005684_sentinel_audit import classify_score, audit_file, VALID_RATINGS, SENTINELS


class TestClassifyScore:
    def test_valid_rating_positive(self):
        for v in [1, 2, 3, 4]:
            assert classify_score(v) == "valid_rating"

    def test_valid_rating_negative(self):
        for v in [-1, -2, -3, -4]:
            assert classify_score(v) == "valid_rating"

    def test_sentinel_8000(self):
        assert classify_score(8000) == "sentinel_8000"

    def test_sentinel_9000(self):
        assert classify_score(9000) == "sentinel_9000"

    def test_sentinel_9999(self):
        assert classify_score(9999) == "sentinel_9999"

    def test_zero_not_valid(self):
        """0 is NOT a producible rating per source code L748-780."""
        assert classify_score(0) == "unexpected_0"
        assert 0 not in VALID_RATINGS

    def test_missing(self):
        assert classify_score(None) == "missing"

    def test_unexpected_value(self):
        assert classify_score(5000) == "unexpected_5000"
        assert classify_score(-5) == "unexpected_-5"
        assert classify_score(100) == "unexpected_100"

    def test_all_sentinels_accounted(self):
        assert SENTINELS == {8000, 9000, 9999}


class TestAuditFile:
    def _make_tsv(self, rows):
        """Create a temporary TSV file from a list of dicts."""
        f = tempfile.NamedTemporaryFile(
            mode='w', suffix='_events.tsv', delete=False,
            prefix='sub-01_ses-01_func_sub-01_ses-01_task-color_run-01_',
            newline='', encoding='utf-8'
        )
        writer = csv.DictWriter(f, fieldnames=[
            "onset", "duration", "color_type", "report_type", "timing_type", "score_eval"
        ], delimiter="\t")
        writer.writeheader()
        for r in rows:
            writer.writerow(r)
        f.close()
        return Path(f.name)

    def test_basic_two_trials(self):
        rows = [
            {"onset": "35.0", "duration": "0", "color_type": "1", "report_type": "Report", "timing_type": "Stim", "score_eval": "9999"},
            {"onset": "42.0", "duration": "0", "color_type": "1", "report_type": "Report", "timing_type": "Eval", "score_eval": "9999"},
            {"onset": "45.0", "duration": "0", "color_type": "2", "report_type": "Report", "timing_type": "Stim", "score_eval": "-4"},
            {"onset": "52.0", "duration": "0", "color_type": "2", "report_type": "Report", "timing_type": "Eval", "score_eval": "-4"},
        ]
        path = self._make_tsv(rows)
        summary, unexpected = audit_file(path)
        assert summary["total_rows"] == 4
        assert summary["total_trials"] == 2
        assert summary["sentinel_9999_total"] == 1
        assert summary["valid_rating_total"] == 1
        assert summary["sentinel_8000_total"] == 0
        assert summary["sentinel_9000_total"] == 0
        assert len(unexpected) == 0
        path.unlink()

    def test_8000_sentinel_detected(self):
        rows = [
            {"onset": "35.0", "duration": "0", "color_type": "1", "report_type": "Report", "timing_type": "Stim", "score_eval": "8000"},
            {"onset": "42.0", "duration": "0", "color_type": "1", "report_type": "Report", "timing_type": "Eval", "score_eval": "8000"},
        ]
        path = self._make_tsv(rows)
        summary, unexpected = audit_file(path)
        assert summary["sentinel_8000_total"] == 1
        assert summary["sentinel_8000_in_report"] == 1
        assert summary["sentinel_8000_first_trial"] == 1
        assert summary["sentinel_8000_subsequent"] == 0
        assert len(unexpected) == 0  # 8000 is a known sentinel, not unexpected
        path.unlink()

    def test_unexpected_value_detected(self):
        rows = [
            {"onset": "35.0", "duration": "0", "color_type": "1", "report_type": "Report", "timing_type": "Stim", "score_eval": "7777"},
            {"onset": "42.0", "duration": "0", "color_type": "1", "report_type": "Report", "timing_type": "Eval", "score_eval": "7777"},
        ]
        path = self._make_tsv(rows)
        summary, unexpected = audit_file(path)
        assert len(unexpected) == 1
        assert unexpected[0]["category"] == "unexpected_7777"
        assert summary.get("cat_unexpected_7777", 0) == 1
        path.unlink()

    def test_first_trial_vs_subsequent(self):
        rows = []
        for i in range(4):  # 2 trials
            score = "9999" if i < 2 else "-3"
            rows.append({"onset": str(35+i*10), "duration": "0", "color_type": "1",
                         "report_type": "Report", "timing_type": "Stim" if i%2==0 else "Eval",
                         "score_eval": score})
        path = self._make_tsv(rows)
        summary, _ = audit_file(path)
        assert summary["sentinel_9999_first_trial"] == 1
        assert summary["sentinel_9999_subsequent"] == 0
        assert summary["valid_rating_first_trial"] == 0
        assert summary["valid_rating_subsequent"] == 1
        path.unlink()

    def test_report_vs_no_report_separation(self):
        rows = [
            {"onset": "35.0", "duration": "0", "color_type": "1", "report_type": "Report", "timing_type": "Stim", "score_eval": "-4"},
            {"onset": "42.0", "duration": "0", "color_type": "1", "report_type": "Report", "timing_type": "Eval", "score_eval": "-4"},
            {"onset": "45.0", "duration": "0", "color_type": "2", "report_type": "No_Report", "timing_type": "Stim", "score_eval": "9999"},
            {"onset": "52.0", "duration": "0", "color_type": "2", "report_type": "No_Report", "timing_type": "Eval", "score_eval": "9999"},
        ]
        path = self._make_tsv(rows)
        summary, _ = audit_file(path)
        assert summary["valid_rating_in_report"] == 1
        assert summary["valid_rating_in_no_report"] == 0
        assert summary["sentinel_9999_in_report"] == 0
        assert summary["sentinel_9999_in_no_report"] == 1
        path.unlink()

    def test_sha256_computed(self):
        rows = [
            {"onset": "1.0", "duration": "0", "color_type": "1", "report_type": "Report", "timing_type": "Stim", "score_eval": "1"},
            {"onset": "2.0", "duration": "0", "color_type": "1", "report_type": "Report", "timing_type": "Eval", "score_eval": "1"},
        ]
        path = self._make_tsv(rows)
        summary, _ = audit_file(path)
        assert len(summary["sha256"]) == 64
        path.unlink()

    def test_missing_value(self):
        rows = [
            {"onset": "1.0", "duration": "0", "color_type": "1", "report_type": "Report", "timing_type": "Stim", "score_eval": ""},
            {"onset": "2.0", "duration": "0", "color_type": "1", "report_type": "Report", "timing_type": "Eval", "score_eval": ""},
        ]
        path = self._make_tsv(rows)
        summary, unexpected = audit_file(path)
        assert summary.get("cat_missing", 0) == 1
        assert len(unexpected) == 1
        assert unexpected[0]["category"] == "missing"
        path.unlink()


class TestSentinelSemantics:
    """Test that the sentinel semantics match the source code findings."""

    def test_valid_ratings_match_source(self):
        """Source code L748-780 produces only {-4,-3,-2,-1,1,2,3,4}."""
        assert VALID_RATINGS == {-4, -3, -2, -1, 1, 2, 3, 4}

    def test_zero_excluded(self):
        """Source code never assigns res_sel = 0."""
        assert 0 not in VALID_RATINGS

    def test_sentinels_do_not_overlap_valid(self):
        assert SENTINELS.isdisjoint(VALID_RATINGS)

    def test_8000_is_sentinel_not_valid(self):
        assert 8000 in SENTINELS
        assert 8000 not in VALID_RATINGS
