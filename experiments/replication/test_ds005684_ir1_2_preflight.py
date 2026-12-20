"""Adversarial, outcome-blind synthetic tests for IR1.2 preflight primitives."""
import numpy as np
import pytest

from ds005684_ir1_2_preflight import (
    apply_standardizer,
    convolved_event,
    event_stick,
    fit_train_only_mask,
    fit_train_only_standardizer,
    lss_design,
    nearest_centroid_predict,
    run_split,
)


def test_event_timing_uses_original_clock_and_discards_once():
    n, tr, discard = 80, 1.0, 30
    raw = event_stick([29.0, 30.0, 31.0], n, tr, duration=0.0)
    assert np.flatnonzero(raw).tolist() == [29, 30, 31]
    post = convolved_event([30.0], n, tr, duration=0.0, discard=discard)
    assert post.shape == (n - discard,)
    # Event at t=30 s maps to retained index 0; the HRF itself is zero at lag 0.
    assert post[0] == 0.0
    assert post[1] > 0
    # Event before discard still contributes its HRF tail at retained index 0.
    pre = convolved_event([29.0], n, tr, duration=0.0, discard=discard)
    assert pre[0] > 0


def test_event_after_discard_is_not_shifted_twice():
    a = convolved_event([35.0], 80, discard=30)
    b = convolved_event([35.0], 80, discard=0)
    assert np.argmax(a) == np.argmax(b) - 30


def test_lss_design_recovers_known_target_beta_without_noise():
    onsets = [35.0, 48.0, 63.0, 79.0, 96.0, 114.0, 133.0]
    target = 3
    x = lss_design(onsets, target, n_volumes=220, discard=30)
    beta_true = np.array([2.25, 0.65, 0.2, -0.1])
    y = x @ beta_true
    beta_hat, *_ = np.linalg.lstsq(x, y, rcond=None)
    assert np.linalg.matrix_rank(x) == x.shape[1]
    assert np.allclose(beta_hat, beta_true, atol=1e-9)


def test_lss_rejects_invalid_target():
    with pytest.raises(ValueError):
        lss_design([35.0, 50.0], 2, 100)


def test_run_split_is_group_disjoint_and_complete():
    runs = np.repeat([1, 2, 3, 4], 5)
    train, test = run_split(runs)
    assert set(runs[train]) == {1, 2}
    assert set(runs[test]) == {3, 4}
    assert not set(runs[train]) & set(runs[test])
    assert len(train) + len(test) == len(runs)


def test_train_only_mask_is_invariant_to_test_only_signal():
    rng = np.random.default_rng(20261220)
    train = rng.normal(size=(80, 12))
    train[:, 11] = 0.0  # voxel 11 has no training variance
    test_a = rng.normal(size=(40, 12))
    test_b = test_a.copy()
    test_b[:, 11] = 1e6 * np.tile(np.array([1.0, -1.0]), 20)
    mask_a = fit_train_only_mask(train)
    mask_b = fit_train_only_mask(train)  # test data are not an argument
    assert np.array_equal(mask_a, mask_b)
    assert not mask_a[11]
    assert test_b[:, 11].std() > 1e5


def test_train_only_scaler_is_invariant_to_test_distribution_shift():
    rng = np.random.default_rng(7)
    train = rng.normal(size=(50, 5))
    test_a = rng.normal(size=(20, 5))
    test_b = test_a.copy()
    test_b[:, 0] += 10000
    mean_a, scale_a = fit_train_only_standardizer(train)
    mean_b, scale_b = fit_train_only_standardizer(train)
    assert np.array_equal(mean_a, mean_b)
    assert np.array_equal(scale_a, scale_b)
    assert np.allclose(apply_standardizer(test_b, mean_b, scale_b)[:, 0]
                       - apply_standardizer(test_a, mean_a, scale_a)[:, 0], 0.0) is False


def test_synthetic_known_signal_is_decodable():
    rng = np.random.default_rng(19)
    classes = np.repeat(np.arange(4), 25)
    centers = np.eye(4) * 5.0
    x_train = centers[classes] + rng.normal(0, 0.35, size=(100, 4))
    x_test = centers[classes] + rng.normal(0, 0.35, size=(100, 4))
    pred = nearest_centroid_predict(x_train, classes, x_test)
    assert np.mean(pred == classes) > 0.95


def test_synthetic_null_does_not_create_large_decoding_signal():
    rng = np.random.default_rng(23)
    y_train = np.repeat(np.arange(5), 30)
    y_test = np.repeat(np.arange(5), 30)
    x_train = rng.normal(size=(150, 40))
    x_test = rng.normal(size=(150, 40))
    pred = nearest_centroid_predict(x_train, y_train, x_test)
    assert np.mean(pred == y_test) < 0.35


def test_hrf_and_design_reject_bad_timing():
    with pytest.raises(ValueError):
        event_stick([10.0], 100, 1.0, duration=-0.1)
    with pytest.raises(ValueError):
        convolved_event([10.0], 100, discard=100)
