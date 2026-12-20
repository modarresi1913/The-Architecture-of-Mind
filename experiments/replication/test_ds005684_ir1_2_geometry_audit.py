"""Synthetic, outcome-blind tests for the IR1.2 NIfTI geometry audit."""
import numpy as np
import nibabel as nib
import json

from ds005684_ir1_2_geometry_audit import audit


def write_run(root, subject, run, affine=None, qform=None, sform=None, tr_seconds=1.0, session=None):
    root.mkdir(parents=True, exist_ok=True)
    metadata = root / "dataset_description.json"
    if not metadata.exists():
        metadata.write_text(json.dumps({
            "DatasetDOI": "doi:10.18112/openneuro.ds005684.v1.0.1",
            "BIDSVersion": "1.9.0",
        }))
    session = f"{run:02d}" if session is None else str(session)
    func = root / subject / f"ses-{session}" / "func"
    func.mkdir(parents=True, exist_ok=True)
    affine = np.eye(4) if affine is None else np.asarray(affine, dtype=float)
    img = nib.Nifti1Image(np.zeros((5, 6, 7, 8), dtype=np.float32), affine)
    img.header.set_xyzt_units("mm", "sec")
    img.header.set_zooms((2.0, 2.0, 2.0, tr_seconds))
    img.set_qform(affine if qform is None else qform, code=1)
    img.set_sform(affine if sform is None else sform, code=1)
    path = func / f"{subject}_ses-{session}_task-color_run-{run:02d}_bold.nii.gz"
    nib.save(img, path)


def test_consistent_within_subject_grid_passes_and_across_subject_difference_is_allowed(tmp_path):
    for run in range(1, 5):
        write_run(tmp_path, "sub-01", run)
    shifted = np.eye(4)
    shifted[0, 3] = 12.0
    for run in range(1, 5):
        write_run(tmp_path, "sub-02", run, affine=shifted)
    result = audit(tmp_path, expected_runs=8, expected_subjects=2)
    assert result["status"] == "PASS"
    assert result["checks"]["within_subject_grid_consistency"] is True
    assert result["checks"]["exact_session_run_inventory"] is True
    assert result["checks"]["across_subject_affine_identity_required"] is False


def test_within_subject_affine_mismatch_blocks_direct_voxelwise_analysis(tmp_path):
    for run in range(1, 5):
        affine = np.eye(4)
        if run == 4:
            affine[0, 3] = 3.0
        write_run(tmp_path, "sub-01", run, affine=affine)
    result = audit(tmp_path, expected_runs=4, expected_subjects=1)
    assert result["status"] == "BLOCKED"
    assert result["checks"]["within_subject_grid_consistency"] is False
    assert result["subjects"][0]["mismatches"][-1]["reasons"] == ["affine"]


def test_coded_qform_sform_disagreement_is_flagged(tmp_path):
    q = np.eye(4)
    s = np.eye(4)
    s[1, 3] = 5.0
    for run in range(1, 5):
        write_run(tmp_path, "sub-01", run, qform=q, sform=s)
    result = audit(tmp_path, expected_runs=4, expected_subjects=1)
    assert result["status"] == "BLOCKED"
    assert all("qform and sform disagree" in row["error"] for row in result["runs"])


def test_missing_run_inventory_is_blocked(tmp_path):
    for run in range(1, 4):
        write_run(tmp_path, "sub-01", run)
    result = audit(tmp_path, expected_runs=4, expected_subjects=1)
    assert result["status"] == "BLOCKED"
    assert result["checks"]["complete_run_inventory"] is False
    assert result["checks"]["exact_session_run_inventory"] is False


def test_uneven_run_counts_across_subjects_are_blocked_even_if_total_is_correct(tmp_path):
    for run in range(1, 4):
        write_run(tmp_path, "sub-01", run)
    for run in range(1, 6):
        write_run(tmp_path, "sub-02", run)
    result = audit(tmp_path, expected_runs=8, expected_subjects=2, expected_runs_per_subject=4)
    assert result["status"] == "BLOCKED"
    assert {x["subject"]: x["within_subject_grid_consistent"] for x in result["subjects"]} == {
        "sub-01": False,
        "sub-02": False,
    }


def test_within_subject_tr_mismatch_is_blocked(tmp_path):
    for run in range(1, 5):
        write_run(tmp_path, "sub-01", run, tr_seconds=1.0 if run < 4 else 1.5)
    result = audit(tmp_path, expected_runs=4, expected_subjects=1)
    assert result["status"] == "BLOCKED"
    assert result["subjects"][0]["mismatches"][-1]["reasons"] == ["temporal_resolution"]


def test_wrong_session_run_pair_is_blocked_even_when_counts_and_geometry_match(tmp_path):
    # Four unique run labels in one session satisfy count-only logic but do not
    # match the pinned ds005684 one-run-per-session inventory.
    for run in range(1, 5):
        write_run(tmp_path, "sub-01", run, session="01")
    result = audit(tmp_path, expected_runs=4, expected_subjects=1)
    assert result["status"] == "BLOCKED"
    assert result["checks"]["complete_run_inventory"] is True
    assert result["checks"]["exact_session_run_inventory"] is False
    assert result["subjects"][0]["missing_session_run_pairs"] == [["02", "02"], ["03", "03"], ["04", "04"]]
    assert result["subjects"][0]["unexpected_session_run_pairs"] == [["01", "02"], ["01", "03"], ["01", "04"]]


def test_wrong_dataset_version_metadata_is_blocked_even_when_headers_are_valid(tmp_path):
    for run in range(1, 5):
        write_run(tmp_path, "sub-01", run)
    metadata = tmp_path / "dataset_description.json"
    metadata.write_text(json.dumps({
        "DatasetDOI": "doi:10.18112/openneuro.ds005684.v1.0.0",
        "BIDSVersion": "1.9.0",
    }))
    result = audit(tmp_path, expected_runs=4, expected_subjects=1)
    assert result["status"] == "BLOCKED"
    assert result["checks"]["pinned_dataset_identity"] is False
    assert any("DatasetDOI mismatch" in error for error in result["errors"])

def test_submillimeter_qform_sform_rounding_difference_is_tolerated(tmp_path):
    q = np.eye(4)
    s = np.eye(4)
    s[1, 3] = 0.0008
    for run in range(1, 5):
        write_run(tmp_path, "sub-01", run, qform=q, sform=s)
    result = audit(tmp_path, expected_runs=4, expected_subjects=1)
    assert result["status"] == "PASS"
    assert result["checks"]["all_headers_pass"] is True
    assert result["checks"]["within_subject_grid_consistency"] is True

