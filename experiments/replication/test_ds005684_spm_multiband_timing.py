"""Tests for SPM-compatible multiband slice timing from BIDS metadata."""
from __future__ import annotations

import json
from pathlib import Path

import pytest

from split_ds005684_sub01_for_spm import check_slice_timing


TIMES = [
    0, 0.5225, 0.065, 0.5875, 0.13, 0.6525, 0.195, 0.7175, 0.26,
    0.7825, 0.325, 0.85, 0.3925, 0.915, 0.4575,
] * 3


def write_sidecar(path: Path, *, times=TIMES, mb=3, tr=1.0):
    path.write_text(json.dumps({
        "SliceTiming": times,
        "MultibandAccelerationFactor": mb,
        "RepetitionTime": tr,
    }), encoding="utf-8")


def test_multiband_times_are_exported_as_45_spm_milliseconds(tmp_path):
    sidecar = tmp_path / "bold.json"
    write_sidecar(sidecar)
    result = check_slice_timing(sidecar)

    assert result["n_slices"] == 45
    assert result["multiband_factor"] == 3
    assert result["spm_input_mode"] == "per-slice acquisition times in milliseconds"
    assert len(result["slice_timing_ms"]) == 45
    assert len(set(result["slice_timing_ms"])) == 15
    assert result["slice_timing_ms"][1] == pytest.approx(522.5)
    assert result["spm_reference_slice_index"] == 1\n    assert result["spm_reference_time_ms"] == pytest.approx(0.0)


def test_rejects_wrong_number_of_multiband_time_groups(tmp_path):
    sidecar = tmp_path / "bold.json"
    write_sidecar(sidecar, times=TIMES[:-1])
    with pytest.raises(ValueError, match="45 SliceTiming"):
        check_slice_timing(sidecar)


def test_rejects_wrong_slice_multiplicity(tmp_path):
    sidecar = tmp_path / "bold.json"
    altered = TIMES.copy()
    altered[0] = 0.01
    write_sidecar(sidecar, times=altered)
    with pytest.raises(ValueError, match="15 distinct|exactly 3 slices"):
        check_slice_timing(sidecar)


def test_rejects_wrong_multiband_factor(tmp_path):
    sidecar = tmp_path / "bold.json"
    write_sidecar(sidecar, mb=2)
    with pytest.raises(ValueError, match="MultibandAccelerationFactor"):
        check_slice_timing(sidecar)

def test_accepts_session_specific_slice_timing_without_reusing_run1_values(tmp_path):
    run1 = tmp_path / "run1.json"
    run2 = tmp_path / "run2.json"
    shifted = [x + 0.002 for x in TIMES]
    write_sidecar(run1)
    write_sidecar(run2, times=shifted)

    first = check_slice_timing(run1)
    second = check_slice_timing(run2)

    assert first["slice_timing_ms"] != second["slice_timing_ms"]
    assert second["spm_reference_time_ms"] == pytest.approx(
        first["spm_reference_time_ms"] + 2.0
    )
    assert second["slice_timing_ranks_match_source"] is True


def test_octave_preprocessor_uses_manifest_reference_slice_one():
    source = Path(__file__).with_name("spm_preprocess_subject_octave.m").read_text(encoding="utf-8")
    assert "run_reference_times(rr) = reference_time_ms;" in source
    assert "spm_reference_slice_index" in source
    assert "median(unique_times_ms)" not in source
