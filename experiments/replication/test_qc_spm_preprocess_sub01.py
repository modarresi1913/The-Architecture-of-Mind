"""Regression tests for full-series preprocessing QC helpers."""
from __future__ import annotations

import numpy as np
import nibabel as nib
import pytest

from qc_spm_preprocess_sub01 import (
    EXPECTED_SHAPE,
    EXPECTED_AFFINE,
    SPM_PREPROCESSING_SCRIPT,
    expected_smoothed_volume_names,
    power_framewise_displacement,
    validate_image_header,
    validate_input_manifest,
)


def test_power_fd_uses_translation_and_rotation_radius():
    motion = np.zeros((3, 6), dtype=float)
    motion[1, 0] = 1.0
    motion[2, 3] = 0.01
    fd = power_framewise_displacement(motion)
    assert fd.tolist() == pytest.approx([1.0, 1.5])


def test_power_fd_rejects_nonfinite_motion():
    motion = np.zeros((4, 6), dtype=float)
    motion[2, 4] = np.nan
    with pytest.raises(ValueError, match="NaN or infinite"):
        power_framewise_displacement(motion)


def test_power_fd_rejects_wrong_shape():
    with pytest.raises(ValueError, match="6 columns"):
        power_framewise_displacement(np.zeros((10, 5)))


def test_header_validator_accepts_expected_grid(tmp_path):
    path = tmp_path / "volume.nii"
    affine = EXPECTED_AFFINE.copy()
    nib.save(nib.Nifti1Image(np.zeros(EXPECTED_SHAPE, dtype=np.int16), affine), path)
    found_affine, record = validate_image_header(path)
    assert np.allclose(found_affine, EXPECTED_AFFINE)
    assert record["shape"] == list(EXPECTED_SHAPE)


def test_header_validator_rejects_wrong_shape(tmp_path):
    path = tmp_path / "wrong.nii"
    nib.save(nib.Nifti1Image(np.zeros((10, 10, 10), dtype=np.int16), np.eye(4)), path)
    with pytest.raises(ValueError, match="expected shape"):
        validate_image_header(path)


def test_header_validator_rejects_wrong_voxel_size(tmp_path):
    path = tmp_path / "wrong-zooms.nii"
    affine = EXPECTED_AFFINE.copy()
    affine[0, 0] = -3.0
    nib.save(nib.Nifti1Image(np.zeros(EXPECTED_SHAPE, dtype=np.int16), affine), path)
    with pytest.raises(ValueError, match="2-mm voxels"):
        validate_image_header(path)

def test_header_validator_reads_and_reports_full_voxel_payload(tmp_path):
    path = tmp_path / "finite.nii"
    data = np.ones(EXPECTED_SHAPE, dtype=np.float32)
    nib.save(nib.Nifti1Image(data, EXPECTED_AFFINE), path)
    _, record = validate_image_header(path)
    assert record["voxel_payload_validation"] == "all voxel values read and finite"
    assert record["voxel_count"] == int(np.prod(EXPECTED_SHAPE))
    assert record["nonzero_voxels"] == record["voxel_count"]


def test_header_validator_rejects_nonfinite_voxel_payload(tmp_path):
    path = tmp_path / "nan.nii"
    data = np.ones(EXPECTED_SHAPE, dtype=np.float32)
    data[0, 0, 0] = np.nan
    nib.save(nib.Nifti1Image(data, EXPECTED_AFFINE), path)
    with pytest.raises(ValueError, match="voxel payload contains NaN"):
        validate_image_header(path)


def test_expected_smoothed_volume_names_are_exact_and_contiguous():
    names = expected_smoothed_volume_names()
    assert len(names) == 832
    assert names[0] == "swar0031.nii"
    assert names[-1] == "swar0862.nii"
    assert names == [f"swar{volume:04d}.nii" for volume in range(31, 863)]


def test_header_validator_rejects_shifted_but_internally_valid_grid(tmp_path):
    path = tmp_path / "shifted.nii"
    affine = EXPECTED_AFFINE.copy()
    affine[0, 3] += 2.0
    nib.save(nib.Nifti1Image(np.zeros(EXPECTED_SHAPE, dtype=np.int16), affine), path)
    with pytest.raises(ValueError, match="declared SPM MNI grid"):
        validate_image_header(path)


def test_qc_provenance_names_the_exact_invoked_spm_script():
    assert SPM_PREPROCESSING_SCRIPT == "experiments/replication/spm_preprocess_subject_octave.m"


def _write_manifest(path, *, reference_delta_ms=0.0, reference_index=1, runs=4, subject="sub-01"):
    run_records = []
    times = [float(i * 10) for i in range(45)]
    for _ in range(runs):
        run_records.append({
            "slice_timing": {
                "slice_timing_ms": times,
                "spm_reference_slice_index": reference_index,
                "spm_reference_time_ms": times[0] + reference_delta_ms,
            }
        })
    path.write_text(__import__("json").dumps({
        "subject": subject,
        "dataset": "OpenNeuro ds005684 v1.0.1",
        "preprocessing_source_commit": "87ac231ed1d282d5e1e5d1bd7d210e65ae1152a0",
        "runs": run_records,
    }), encoding="utf-8")


def test_input_manifest_accepts_four_valid_bids_slice1_references(tmp_path):
    path = tmp_path / "input-manifest.json"
    _write_manifest(path)
    result = validate_input_manifest(path, expected_subject="01")
    assert result["status"] == "PASS"
    assert result["runs_validated"] == 4
    assert all(r["reference_slice_index"] == 1 for r in result["runs"])


def test_input_manifest_rejects_median_or_other_reference_time(tmp_path):
    path = tmp_path / "input-manifest.json"
    _write_manifest(path, reference_delta_ms=20.0)
    with pytest.raises(ValueError, match="does not equal BIDS slice-1 time"):
        validate_input_manifest(path)


def test_input_manifest_rejects_wrong_reference_slice_index(tmp_path):
    path = tmp_path / "input-manifest.json"
    _write_manifest(path, reference_index=8)
    with pytest.raises(ValueError, match="reference slice must be 1"):
        validate_input_manifest(path)


def test_input_manifest_rejects_incomplete_four_run_manifest(tmp_path):
    path = tmp_path / "input-manifest.json"
    _write_manifest(path, runs=3)
    with pytest.raises(ValueError, match="Expected four run timing records"):
        validate_input_manifest(path)


def test_input_manifest_rejects_subject_identity_mismatch(tmp_path):
    path = tmp_path / "input-manifest.json"
    _write_manifest(path, subject="sub-03")
    with pytest.raises(ValueError, match="does not match requested sub-01"):
        validate_input_manifest(path, expected_subject="01")


def test_input_manifest_rejects_unpinned_dataset_source(tmp_path):
    path = tmp_path / "input-manifest.json"
    _write_manifest(path)
    data = __import__("json").loads(path.read_text(encoding="utf-8"))
    data["preprocessing_source_commit"] = "unverified"
    path.write_text(__import__("json").dumps(data), encoding="utf-8")
    with pytest.raises(ValueError, match="pinned OpenNeuro v1.0.1 source commit"):
        validate_input_manifest(path, expected_subject="01")


def test_input_manifest_rejects_wrong_dataset_label(tmp_path):
    path = tmp_path / "input-manifest.json"
    _write_manifest(path)
    data = __import__("json").loads(path.read_text(encoding="utf-8"))
    data["dataset"] = "different dataset"
    path.write_text(__import__("json").dumps(data), encoding="utf-8")
    with pytest.raises(ValueError, match="dataset must be"):
        validate_input_manifest(path, expected_subject="01")


def test_input_manifest_rejects_missing_file(tmp_path):
    with pytest.raises(FileNotFoundError, match="Missing preprocessing input manifest"):
        validate_input_manifest(tmp_path / "missing.json", expected_subject="01")
