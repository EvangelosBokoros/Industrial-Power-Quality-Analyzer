from __future__ import annotations

import pandas as pd
import pytest

from power_quality_analyzer.transformations import (
    apply_multiplier,
    apply_polarity_and_reactive_power_handling,
)


def test_multiplier_scales_only_original_supported_columns(base_measurements):
    df = base_measurements.copy()
    df["Unrelated"] = [1.0, 2.0, 3.0]
    apply_multiplier(df, 2.0)

    assert df["kW"].tolist() == [20.0, 40.0, 60.0]
    assert df["A RMS"].tolist() == [40.0, 60.0, 80.0]
    assert df["H13 A rms"].tolist() == pytest.approx([0.08, 0.16, 0.24])
    assert df["Unrelated"].tolist() == [1.0, 2.0, 3.0]
    # Percent harmonics are intentionally not scaled by the original program.
    assert df["H3 A %rms"].tolist() == [2.5, 2.0, 1.75]


def test_no_multiplier_changes_nothing(base_measurements):
    df = base_measurements.copy()
    expected = df.copy()
    apply_multiplier(df, None)
    pd.testing.assert_frame_equal(df, expected)


def test_negative_mean_kw_creates_absolute_kw_pf_and_dpf_columns(base_measurements):
    df = base_measurements.copy()
    df["kW"] = [-10.0, -20.0, -30.0]
    df["PF"] = [-0.8, -0.9, -1.0]
    df["DPF"] = [-0.81, -0.91, -0.99]

    apply_polarity_and_reactive_power_handling(df)

    assert df["kW_abs"].tolist() == [10.0, 20.0, 30.0]
    assert df["PF_abs"].tolist() == [0.8, 0.9, 1.0]
    assert df["DPF_abs"].tolist() == [0.81, 0.91, 0.99]


def test_positive_mean_kw_does_not_create_absolute_kw_pf_dpf(base_measurements):
    df = base_measurements.copy()
    apply_polarity_and_reactive_power_handling(df)
    assert "kW_abs" not in df.columns
    assert "PF_abs" not in df.columns
    assert "DPF_abs" not in df.columns


def test_mixed_kw_uses_mean_sign_rule_not_row_by_row_rule(base_measurements):
    df = base_measurements.copy()
    df["kW"] = [-100.0, 10.0, 20.0]
    apply_polarity_and_reactive_power_handling(df)
    assert "kW_abs" in df.columns


def test_kvar_absolute_column_is_always_created_when_kvar_exists(base_measurements):
    df = base_measurements.copy()
    apply_polarity_and_reactive_power_handling(df)
    assert df["kVAR_abs"].tolist() == [4.0, 5.0, 6.0]


def test_missing_optional_columns_are_tolerated():
    df = pd.DataFrame({"Time": ["12:00"], "V RMS": [400.0]})
    result = apply_polarity_and_reactive_power_handling(df)
    assert list(result.columns) == ["Time", "V RMS"]
