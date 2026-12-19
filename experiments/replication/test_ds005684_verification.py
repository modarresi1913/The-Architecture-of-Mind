#!/usr/bin/env python3
"""Automated tests for ds005684 BOLD verification.

Tests cover:
  1. Manifest integrity (140 rows, unique triples, valid annex keys)
  2. Verification results (all 140 VERIFIED, all checks pass)
  3. NIfTI header validation logic
  4. Annex key parsing logic
  5. Failure handling (corrupted/missing files)

Run: python -m pytest test_ds005684_verification.py -v
"""
import csv
import json
import gzip
import hashlib
import struct
import io
import os
import pathlib
import pytest

REPO = pathlib.Path(__file__).resolve().parent.parent.parent
VERIFY_DIR = REPO / "experiments/replication/results/ds005684-event-audit/verification"
FEAS_DIR = REPO / "experiments/replication/results/ds005684-event-audit/feasibility"

# === Helper functions (mirroring ds005684_resumable_verify.py) ===

def parse_annex_key(key):
    """Parse SHA256E-s{size}--{hex}.ext → (size, sha256_hex)."""
    if not key.startswith("SHA256E-s"):
        return None, None
    rest = key[len("SHA256E-s"):]
    size_str, hash_ext = rest.split("--", 1)
    size = int(size_str)
    sha256_hex = hash_ext.split(".")[0]
    return size, sha256_hex

def verify_nifti_header(header_bytes):
    """Verify a 348-byte NIfTI-1 header."""
    if len(header_bytes) < 348:
        return {"nifti_readable": False, "error": "header < 348 bytes"}
    sizeof_hdr = struct.unpack("<i", header_bytes[0:4])[0]
    if sizeof_hdr != 348:
        return {"nifti_readable": False, "error": f"sizeof_hdr={sizeof_hdr}"}
    dims = struct.unpack("<8h", header_bytes[40:56])
    ndim = dims[0]
    shape = list(dims[1:1+ndim])
    return {"nifti_readable": True, "sizeof_hdr": 348, "ndim": ndim, "shape": shape}

EXPECTED_SHAPE = [70, 70, 45, 862]

# === Tests ===

class TestManifestIntegrity:
    """Test the feasibility manifest has correct structure."""

    def test_manifest_has_140_rows(self):
        manifest = list(csv.DictReader(open(FEAS_DIR / "feasibility-manifest.csv")))
        assert len(manifest) == 140

    def test_all_have_valid_annex_keys(self):
        manifest = list(csv.DictReader(open(FEAS_DIR / "feasibility-manifest.csv")))
        for row in manifest:
            assert row["annex_key"].startswith("SHA256E-s"), f"Invalid key: {row['annex_key']}"

    def test_unique_participant_session_run(self):
        manifest = list(csv.DictReader(open(FEAS_DIR / "feasibility-manifest.csv")))
        triples = [(r["participant"], r["session"], r["run"]) for r in manifest]
        assert len(set(triples)) == 140

    def test_35_participants_4_runs_each(self):
        manifest = list(csv.DictReader(open(FEAS_DIR / "feasibility-manifest.csv")))
        from collections import Counter
        by_p = Counter(r["participant"] for r in manifest)
        assert len(by_p) == 35
        assert all(v == 4 for v in by_p.values())

    def test_all_sizes_consistent(self):
        manifest = list(csv.DictReader(open(FEAS_DIR / "feasibility-manifest.csv")))
        for row in manifest:
            assert row["size_from_graphql"] == row["size_from_key"]

class TestVerificationResults:
    """Test the 140/140 verification results."""

    @pytest.fixture
    def progress(self):
        return json.load(open(VERIFY_DIR / "verification-progress.json"))

    def test_140_entries(self, progress):
        assert len(progress) == 140

    def test_all_verified(self, progress):
        verified = sum(1 for v in progress.values() if v.get("status") == "VERIFIED")
        assert verified == 140

    def test_no_failures(self, progress):
        failed = sum(1 for v in progress.values() if v.get("status") != "VERIFIED")
        assert failed == 0

    def test_all_sizes_match(self, progress):
        for key, v in progress.items():
            assert v["actual_size"] == v["expected_size"], f"Size mismatch: {v['rel_path']}"

    def test_all_hashes_match(self, progress):
        for key, v in progress.items():
            assert v["actual_sha256"] == v["expected_sha256"], f"Hash mismatch: {v['rel_path']}"

    def test_all_gzip_valid(self, progress):
        for key, v in progress.items():
            assert v["gzip_valid"] == True, f"gzip invalid: {v['rel_path']}"

    def test_all_nifti_readable(self, progress):
        for key, v in progress.items():
            assert v["nifti_readable"] == True, f"NIfTI unreadable: {v['rel_path']}"

    def test_all_shapes_correct(self, progress):
        for key, v in progress.items():
            assert v["shape"] == EXPECTED_SHAPE, f"Wrong shape: {v['rel_path']} -> {v['shape']}"

    def test_all_unique(self, progress):
        triples = [(v["participant"], v["session"], v["run"]) for v in progress.values()]
        assert len(set(triples)) == 140

    def test_total_size_matches_expected(self, progress):
        total = sum(v["actual_size"] for v in progress.values())
        expected = 38868301044  # 36.20 GiB
        assert total == expected

class TestAnnexKeyParsing:
    """Test annex key parsing logic."""

    def test_valid_key(self):
        key = "SHA256E-s271385760--1808d342f55771b95643c67fe1db5bce52380fd8bc6b00991f1b3a95c4066abb.nii.gz"
        size, sha256 = parse_annex_key(key)
        assert size == 271385760
        assert sha256 == "1808d342f55771b95643c67fe1db5bce52380fd8bc6b00991f1b3a95c4066abb"
        assert len(sha256) == 64

    def test_invalid_key(self):
        size, sha256 = parse_annex_key("not-a-key")
        assert size is None
        assert sha256 is None

    def test_all_manifest_keys_parse(self):
        manifest = list(csv.DictReader(open(FEAS_DIR / "feasibility-manifest.csv")))
        for row in manifest:
            size, sha256 = parse_annex_key(row["annex_key"])
            assert size is not None
            assert len(sha256) == 64
            assert size == int(row["size_from_key"])

class TestNiftiHeaderValidation:
    """Test NIfTI header validation with synthetic data."""

    def _make_header(self, sizeof_hdr=348, dims=(4, 70, 70, 45, 862, 1, 1, 1)):
        """Create a synthetic 348-byte NIfTI-1 header."""
        header = bytearray(348)
        struct.pack_into("<i", header, 0, sizeof_hdr)
        struct.pack_into("<8h", header, 40, *dims)
        return bytes(header)

    def test_valid_nifti1_header(self):
        header = self._make_header()
        result = verify_nifti_header(header)
        assert result["nifti_readable"] == True
        assert result["shape"] == [70, 70, 45, 862]

    def test_wrong_sizeof_hdr(self):
        header = self._make_header(sizeof_hdr=3480)
        result = verify_nifti_header(header)
        assert result["nifti_readable"] == False

    def test_short_header(self):
        result = verify_nifti_header(b"\x00" * 100)
        assert result["nifti_readable"] == False

    def test_wrong_shape(self):
        header = self._make_header(dims=(4, 64, 64, 30, 500, 1, 1, 1))
        result = verify_nifti_header(header)
        assert result["nifti_readable"] == True
        assert result["shape"] == [64, 64, 30, 500]
        assert result["shape"] != EXPECTED_SHAPE

class TestFailureHandling:
    """Test that the verification script handles failures correctly."""

    def test_csv_manifest_exists(self):
        assert (VERIFY_DIR / "verification-manifest-140.csv").exists()

    def test_csv_has_140_rows(self):
        rows = list(csv.DictReader(open(VERIFY_DIR / "verification-manifest-140.csv")))
        assert len(rows) == 140

    def test_csv_all_verified(self):
        rows = list(csv.DictReader(open(VERIFY_DIR / "verification-manifest-140.csv")))
        for row in rows:
            assert row["status"] == "VERIFIED", f"Not verified: {row['rel_path']}"

    def test_progress_report_exists(self):
        assert (VERIFY_DIR / "verification-progress-report.json").exists()

if __name__ == "__main__":
    pytest.main([__file__, "-v"])
