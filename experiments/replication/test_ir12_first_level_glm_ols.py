import numpy as np
import pytest

from ir12_first_level_glm_ols import (
    contrast_t_map,
    fit_ols_chunk,
    target_report_contrast,
    validate_design,
)


def test_rank_deficient_design_is_rejected():
    x = np.column_stack([np.ones(20), np.ones(20)])
    with pytest.raises(ValueError, match="Rank-deficient"):
        validate_design(x)


def test_ols_recovers_noise_free_coefficients():
    rng = np.random.default_rng(42)
    x = np.column_stack([np.ones(100), rng.normal(size=(100, 3))])
    truth = np.array([[2.0, -1.0], [0.5, 1.0], [-0.25, 0.2], [1.5, -0.5]])
    y = x @ truth
    fit = fit_ols_chunk(x, y)
    assert np.allclose(fit.beta, truth, atol=1e-10)
    assert np.allclose(fit.residual_variance, 0.0, atol=1e-20)
    assert fit.residual_df == 96


def test_ols_chunk_matches_independent_voxelwise_lstsq():
    rng = np.random.default_rng(7)
    x = np.column_stack([np.ones(80), rng.normal(size=(80, 4))])
    y = rng.normal(size=(80, 3))
    fit = fit_ols_chunk(x, y)
    expected = np.column_stack([np.linalg.lstsq(x, y[:, j], rcond=None)[0] for j in range(3)])
    assert np.allclose(fit.beta, expected, atol=1e-10)


def test_target_contrast_is_equal_weight_and_directional():
    names = [f"target_Report_color_{i}" for i in range(1, 10)]
    names += [f"target_No_Report_color_{i}" for i in range(1, 10)]
    names += ["intercept", "motion_1"]
    c = target_report_contrast(names)
    assert np.isclose(c[:9].sum(), 1.0)
    assert np.isclose(c[9:18].sum(), -1.0)
    assert np.all(c[18:] == 0)


def test_contrast_t_is_positive_for_positive_effect():
    rng = np.random.default_rng(123)
    x = np.column_stack([np.ones(120), rng.normal(size=(120, 2))])
    beta = np.array([[0.0], [2.0], [0.0]])
    y = x @ beta + rng.normal(scale=0.1, size=(120, 1))
    fit = fit_ols_chunk(x, y)
    t = contrast_t_map(x, fit, np.array([0.0, 1.0, 0.0]))
    assert t.shape == (1,)
    assert t[0] > 0


def test_nonfinite_bold_is_rejected():
    x = np.column_stack([np.ones(20), np.arange(20.0)])
    y = np.ones((20, 2))
    y[2, 1] = np.nan
    with pytest.raises(ValueError, match="NaN or infinite"):
        fit_ols_chunk(x, y)
