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
