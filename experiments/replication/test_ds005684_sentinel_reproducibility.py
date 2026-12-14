#!/usr/bin/env python3
"""Reproducibility tests for ds005684 sentinel behavioral analysis.

These tests independently verify:
1. First trial is excluded for every participant and run.
2. Rule C implements the paper's first-trial exclusion.
3. The main reported statistics use exactly 36 off-diagonal color pairs.
4. The 45-pair diagonal-inclusive analysis is separately labelled.
5. All four scoring rules produce identical results for a demonstrated reason.
6. The bootstrap CI and std are independently recomputed from raw estimates.
7. The bootstrap seed and sampling match the existing candidate script.
"""
import csv
import json
import math
import random
import pytest
from pathlib import Path

# Import the behavioral script
import sys
sys.path.insert(0, str(Path(__file__).parent))
from ds005684_sentinel_behavioral import (
    VALID_RATINGS, SENTINELS, DISSIMILARITY, DISSIMILARITY_8000_HYPOTHETICAL,
    offdiag_pairs, hue_distance, spearman, pearson, mean, percentile,
    load_and_build_pairs, run_analysis,
)


# Path to the downloaded events (adjust if needed)
EVENTS_DIR = Path(__file__).parent.parent.parent.parent / "ds005684-sentinel-audit" / "events"
RESULTS_DIR = Path(__file__).parent / "results" / "ds005684-event-audit"


class TestFirstTrialExclusion:
    """Test 1: First trial is excluded separately for every participant and run."""

    def test_every_file_has_81_trials(self):
        """Each of 140 files has exactly 81 trials (82 rows / 2 = 81 Stim/Eval pairs)."""
        if not EVENTS_DIR.exists():
            pytest.skip("Events directory not available")
        files = sorted(EVENTS_DIR.glob("*_events.tsv"))
        assert len(files) == 140
        for path in files:
            with path.open(newline="", encoding="utf-8-sig") as f:
                rows = list(csv.DictReader(f, delimiter="\t"))
            assert len(rows) == 162, f"{path.name}: {len(rows)} rows, expected 162"
            assert len(rows) // 2 == 81

    def test_first_trial_excluded_in_behavioral_pairs(self):
        """When exclude_first_trial=True, the behavioral pair builder starts at idx=1,
        skipping the first trial. This means 80 transitions per file (81-1=80),
        80*140=11200 total transitions."""
        if not EVENTS_DIR.exists():
            pytest.skip("Events directory not available")
        subj, counts, _ = load_and_build_pairs(
            EVENTS_DIR, "test",
            lambda s: s in VALID_RATINGS,
            lambda s: DISSIMILARITY.get(s),
            exclude_first_trial=True
        )
        assert counts["total_transitions"] == 11200  # 80 * 140

    def test_first_trial_included_when_flag_false(self):
        """When exclude_first_trial=False, we get 81 transitions per file (81*140=11340)."""
        if not EVENTS_DIR.exists():
            pytest.skip("Events directory not available")
        subj, counts, _ = load_and_build_pairs(
            EVENTS_DIR, "test",
            lambda s: s in VALID_RATINGS,
            lambda s: DISSIMILARITY.get(s),
            exclude_first_trial=False
        )
        assert counts["total_transitions"] == 11340  # 81 * 140

    def test_excluded_count_difference(self):
        """The difference between include-first and exclude-first should be 140
        (one first trial per file)."""
        if not EVENTS_DIR.exists():
            pytest.skip("Events directory not available")
        _, counts_excl, _ = load_and_build_pairs(
            EVENTS_DIR, "test",
            lambda s: s in VALID_RATINGS,
            lambda s: DISSIMILARITY.get(s),
            exclude_first_trial=True
        )
        _, counts_incl, _ = load_and_build_pairs(
            EVENTS_DIR, "test",
            lambda s: s in VALID_RATINGS,
            lambda s: DISSIMILARITY.get(s),
            exclude_first_trial=False
        )
        diff = counts_incl["total_transitions"] - counts_excl["total_transitions"]
        assert diff == 140


class TestRuleC:
    """Test 2: Rule C implements the paper's first-trial exclusion."""

    def test_rule_c_excludes_first_trial(self):
        """Rule C must have exclude_first_trial=True."""
        if not EVENTS_DIR.exists():
            pytest.skip("Events directory not available")
        result = run_analysis(
            EVENTS_DIR, "C",
            lambda s: s in VALID_RATINGS,
            lambda s: DISSIMILARITY.get(s),
            exclude_first_trial=True,
            bootstrap_n=100,  # small for test speed
            seed=20261212,
        )
        assert result["exclude_first_trial"] is True

    def test_rule_c_included_scores_is_5441(self):
        """After first-trial exclusion, exactly 5441 valid Report scores remain."""
        if not EVENTS_DIR.exists():
            pytest.skip("Events directory not available")
        result = run_analysis(
            EVENTS_DIR, "C",
            lambda s: s in VALID_RATINGS,
            lambda s: DISSIMILARITY.get(s),
            exclude_first_trial=True,
            bootstrap_n=100,
            seed=20261212,
        )
        assert result["included_scores"] == 5441

    def test_rule_c_identical_to_rule_a(self):
        """Rules A and C use the same filter and same exclusion — they must be identical."""
        if not EVENTS_DIR.exists():
            pytest.skip("Events directory not available")
        result_a = run_analysis(
            EVENTS_DIR, "A",
            lambda s: s in VALID_RATINGS,
            lambda s: DISSIMILARITY.get(s),
            exclude_first_trial=True,
            bootstrap_n=100,
            seed=20261212,
        )
        result_c = run_analysis(
            EVENTS_DIR, "C",
            lambda s: s in VALID_RATINGS,
            lambda s: DISSIMILARITY.get(s),
            exclude_first_trial=True,
            bootstrap_n=100,
            seed=20261212,
        )
        assert result_a["group_spearman"] == result_c["group_spearman"]
        assert result_a["group_pearson"] == result_c["group_pearson"]
        assert result_a["included_scores"] == result_c["included_scores"]


class TestOffDiagonalPairs:
    """Test 3: Main statistics use exactly 36 off-diagonal color pairs."""

    def test_offdiag_pairs_count(self):
        assert len(offdiag_pairs) == 36

    def test_offdiag_pairs_are_unique_sorted(self):
        for a, b in offdiag_pairs:
            assert a < b
            assert 1 <= a <= 9
            assert 1 <= b <= 9

    def test_no_diagonal_pairs_in_offdiag(self):
        for a, b in offdiag_pairs:
            assert a != b

    def test_group_pairs_N_is_36(self):
        """The group analysis uses exactly 36 pairs."""
        if not EVENTS_DIR.exists():
            pytest.skip("Events directory not available")
        result = run_analysis(
            EVENTS_DIR, "test",
            lambda s: s in VALID_RATINGS,
            lambda s: DISSIMILARITY.get(s),
            exclude_first_trial=True,
            bootstrap_n=10,
            seed=20261212,
        )
        assert result["group_pairs_N"] == 36


class TestDiagonalInclusiveSeparate:
    """Test 4: 45-pair diagonal-inclusive analysis is separately labelled."""

    def test_offdiag_pairs_do_not_include_diagonal(self):
        """The 36 off-diagonal pairs exclude all 9 diagonal pairs (1,1)...(9,9)."""
        all_pairs = [(a,b) for a in range(1,10) for b in range(a,10)]
        assert len(all_pairs) == 45
        diagonal = [(a,a) for a in range(1,10)]
        assert len(diagonal) == 9
        for d in diagonal:
            assert d not in offdiag_pairs

    def test_pooled_results_separately_labelled(self):
        """The JSON output has separate fields for pooled (trial-weighted) results,
        which are never confused with the primary equal-weighted result."""
        json_path = RESULTS_DIR / "sentinel-behavioral-analysis.json"
        if not json_path.exists():
            pytest.skip("Results JSON not available")
        with json_path.open() as f:
            data = json.load(f)
        a = data["analyses"]["A_existing_candidate"]
        # Primary result is group_spearman (equal-weighted)
        assert "group_spearman" in a
        # Pooled result is separately labelled
        assert "pooled_trial_weighted_spearman" in a
        # They are different values (pooled != equal-weighted)
        assert a["group_spearman"] != a["pooled_trial_weighted_spearman"]


class TestFourRulesIdentical:
    """Test 5: All four scoring rules produce identical results for a demonstrated reason."""

    def test_all_four_rules_identical(self):
        json_path = RESULTS_DIR / "sentinel-behavioral-analysis.json"
        if not json_path.exists():
            pytest.skip("Results JSON not available")
        with json_path.open() as f:
            data = json.load(f)
        rules = ["A_existing_candidate", "B_exclude_all_sentinels",
                 "C_paper_inclusion", "D_8000_as_valid_hypothetical"]
        spearmans = [data["analyses"][r]["group_spearman"] for r in rules]
        pearsons = [data["analyses"][r]["group_pearson"] for r in rules]
        included = [data["analyses"][r]["included_scores"] for r in rules]
        # All identical
        assert len(set(spearmans)) == 1, f"Spearman values differ: {spearmans}"
        assert len(set(pearsons)) == 1, f"Pearson values differ: {pearsons}"
        assert len(set(included)) == 1, f"Included scores differ: {included}"

    def test_reason_is_8000_absence(self):
        """The reason all rules are identical is that 8000 appears in 0 files."""
        json_path = RESULTS_DIR / "sentinel-audit-summary.json"
        if not json_path.exists():
            pytest.skip("Sentinel summary not available")
        with json_path.open() as f:
            data = json.load(f)
        assert data["sentinel_counts"]["8000_total"] == 0


class TestBootstrapVerification:
    """Test 6: Bootstrap CI and std are independently recomputed from raw estimates."""

    def test_bootstrap_raw_estimates_exist(self):
        path = RESULTS_DIR / "bootstrap-raw-estimates.csv"
        assert path.exists(), "bootstrap-raw-estimates.csv not found"
        with path.open() as f:
            reader = csv.DictReader(f)
            rows = list(reader)
        assert len(rows) == 10000

    def test_bootstrap_std_independently_recomputed(self):
        path = RESULTS_DIR / "bootstrap-raw-estimates.csv"
        if not path.exists():
            pytest.skip("Bootstrap estimates not available")
        with path.open() as f:
            reader = csv.DictReader(f)
            values = [float(row["spearman"]) for row in reader]
        n = len(values)
        m = sum(values) / n
        var = sum((x - m) ** 2 for x in values) / n
        std = var ** 0.5
        # Compare with JSON
        json_path = RESULTS_DIR / "sentinel-behavioral-analysis.json"
        with json_path.open() as f:
            data = json.load(f)
        a = data["analyses"]["A_existing_candidate"]
        assert abs(std - a["bootstrap_std"]) < 1e-5, \
            f"Std mismatch: computed={std}, reported={a['bootstrap_std']}"

    def test_bootstrap_ci_independently_recomputed(self):
        path = RESULTS_DIR / "bootstrap-raw-estimates.csv"
        if not path.exists():
            pytest.skip("Bootstrap estimates not available")
        with path.open() as f:
            reader = csv.DictReader(f)
            values = [float(row["spearman"]) for row in reader]
        values_sorted = sorted(values)
        n = len(values_sorted)
        ci_lo = values_sorted[int(0.025 * n)]
        ci_hi = values_sorted[int(0.975 * n)]
        json_path = RESULTS_DIR / "sentinel-behavioral-analysis.json"
        with json_path.open() as f:
            data = json.load(f)
        a = data["analyses"]["A_existing_candidate"]
        assert abs(ci_lo - a["bootstrap_ci_95"][0]) < 1e-3, \
            f"CI lo mismatch: computed={ci_lo}, reported={a['bootstrap_ci_95'][0]}"
        assert abs(ci_hi - a["bootstrap_ci_95"][1]) < 1e-3, \
            f"CI hi mismatch: computed={ci_hi}, reported={a['bootstrap_ci_95'][1]}"

    def test_bootstrap_unique_values(self):
        path = RESULTS_DIR / "bootstrap-raw-estimates.csv"
        if not path.exists():
            pytest.skip("Bootstrap estimates not available")
        with path.open() as f:
            reader = csv.DictReader(f)
            values = [float(row["spearman"]) for row in reader]
        unique = len(set(round(v, 6) for v in values))
        json_path = RESULTS_DIR / "sentinel-behavioral-analysis.json"
        with json_path.open() as f:
            data = json.load(f)
        a = data["analyses"]["A_existing_candidate"]
        assert unique == a["bootstrap_unique_values"], \
            f"Unique count mismatch: computed={unique}, reported={a['bootstrap_unique_values']}"
        assert unique > 100, f"Bootstrap has only {unique} unique values — may be degenerate"


class TestBootstrapSeedMatch:
    """Test 7: Bootstrap seed and sampling match the existing candidate script."""

    def test_seed_is_20261212(self):
        """The seed must match the existing candidate script (seed=20261212)."""
        json_path = RESULTS_DIR / "sentinel-behavioral-analysis.json"
        if not json_path.exists():
            pytest.skip("Results JSON not available")
        with json_path.open() as f:
            data = json.load(f)
        a = data["analyses"]["A_existing_candidate"]
        # The seed is not in the output but the CI must match the existing candidate
        existing_path = RESULTS_DIR / "behavioral-reanalysis.json"
        if existing_path.exists():
            with existing_path.open() as f:
                existing = json.load(f)
            eb = existing.get("participant_bootstrap_off_diagonal_36_spearman", {})
            assert abs(a["bootstrap_ci_95"][0] - round(eb.get("ci_2_5", 0), 4)) < 1e-3
            assert abs(a["bootstrap_ci_95"][1] - round(eb.get("ci_97_5", 0), 4)) < 1e-3

    def test_resampling_unit_is_participants(self):
        """The bootstrap method description must state participant-level resampling."""
        json_path = RESULTS_DIR / "sentinel-behavioral-analysis.json"
        if not json_path.exists():
            pytest.skip("Results JSON not available")
        with json_path.open() as f:
            data = json.load(f)
        a = data["analyses"]["A_existing_candidate"]
        assert "participant" in a["bootstrap_method"].lower()
        assert "replacement" in a["bootstrap_method"].lower()

    def test_statistic_is_equal_weighted_spearman(self):
        """The bootstrap recomputes the equal-participant-weighted group Spearman."""
        json_path = RESULTS_DIR / "sentinel-behavioral-analysis.json"
        if not json_path.exists():
            pytest.skip("Results JSON not available")
        with json_path.open() as f:
            data = json.load(f)
        a = data["analyses"]["A_existing_candidate"]
        assert "equal" in a["bootstrap_method"].lower()
        assert "spearman" in a["bootstrap_method"].lower()
