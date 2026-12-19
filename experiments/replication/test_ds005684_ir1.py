#!/usr/bin/env python3
"""Automated tests for ds005684 IR1 independent reconstruction.

Tests cover:
  1. Input manifest integrity (140 rows, all hashes match)
  2. Group results structure and values
  3. Per-subject results (35 participants, all OK)
  4. Chance level justification
  5. CV design (fold-local, no leakage)
  6. Permutation test structure
  7. Null result preservation

Run: python -m pytest test_ds005684_ir1.py -v
"""
import csv, json, pathlib, pytest

REPO = pathlib.Path(__file__).resolve().parent.parent.parent
IR1_DIR = REPO / "experiments/replication/results/ds005684-independent-reconstruction"

class TestInputManifest:
    def test_manifest_exists(self):
        assert (IR1_DIR / "input-manifest.csv").exists()

    def test_140_rows(self):
        rows = list(csv.DictReader(open(IR1_DIR / "input-manifest.csv")))
        assert len(rows) == 140

    def test_all_hashes_match(self):
        rows = list(csv.DictReader(open(IR1_DIR / "input-manifest.csv")))
        for r in rows:
            assert r["match"] == "True", f"Hash mismatch: {r['rel_path']}"

class TestGroupResults:
    @pytest.fixture
    def group(self):
        return json.load(open(IR1_DIR / "group-results.json"))

    def test_n_subjects_35(self, group):
        assert group["n_subjects"] == 35

    def test_chance_level(self, group):
        assert abs(group["chance_level"] - 1/9) < 0.001

    def test_mean_accuracy_near_chance(self, group):
        assert abs(group["mean_accuracy"] - 0.1111) < 0.05

    def test_not_significant(self, group):
        assert group["significant_holm_0.05"] == False

    def test_null_interpretation(self, group):
        assert group["interpretation"] == "NULL"

    def test_seed_documented(self, group):
        assert group["seed"] == 20261217

    def test_cv_design_documented(self, group):
        assert "fold-local" in group["cv_design"]

class TestPerSubjectResults:
    def test_35_participants(self):
        rows = list(csv.DictReader(open(IR1_DIR / "per-subject-results.csv")))
        assert len(rows) == 35

    def test_all_ok(self):
        rows = list(csv.DictReader(open(IR1_DIR / "per-subject-results.csv")))
        for r in rows:
            assert r["status"] == "OK", f"Failed: {r['participant']}"

    def test_accuracies_in_range(self):
        rows = list(csv.DictReader(open(IR1_DIR / "per-subject-results.csv")))
        for r in rows:
            acc = float(r["decoding_accuracy"])
            assert 0.0 <= acc <= 1.0

    def test_n_permutations_documented(self):
        rows = list(csv.DictReader(open(IR1_DIR / "per-subject-results.csv")))
        for r in rows:
            assert int(r["n_permutations"]) == 50

class TestChanceLevel:
    def test_chance_justified(self):
        group = json.load(open(IR1_DIR / "group-results.json"))
        assert "9 balanced classes" in group["chance_justification"]

class TestArtifacts:
    def test_environment_lock_exists(self):
        assert (IR1_DIR / "environment-lock.txt").exists()

    def test_sha256sums_exists(self):
        assert (IR1_DIR / "SHA256SUMS").exists()

    def test_analysis_log_exists(self):
        assert (IR1_DIR / "analysis-log.txt").exists()

if __name__ == "__main__":
    pytest.main([__file__, "-v"])
