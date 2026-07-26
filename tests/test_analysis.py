from __future__ import annotations

import pandas as pd
import pytest

from power_quality_analyzer.analysis import (
    calculate_statistics,
    select_statistics_columns,
    should_create_harmonic_detail_charts,
)
from power_quality_analyzer.transformations import apply_polarity_and_reactive_power_handling


def test_statistics_preserve_original_column_order(base_measurements):
    df = base_measurements.copy()
    apply_polarity_and_reactive_power_handling(df)
    columns = select_statistics_columns(df)
    assert columns[:9] == (
        "kW",
        "kVA",
        "kVAR_abs",
        "PF",
        "DPF",
        "V RMS",
        "V %THD RMS",
        "A RMS",
        "A %THD RMS",
    )


def test_statistics_use_absolute_columns_after_negative_kw_detection(base_measurements):
    df = base_measurements.copy()
    df["kW"] = [-10.0, -20.0, -30.0]
    df["PF"] = [-0.8, -0.9, -1.0]
    df["DPF"] = [-0.81, -0.91, -0.99]
    apply_polarity_and_reactive_power_handling(df)

    stats = calculate_statistics(df)
    assert stats.columns[0] == "kW_abs"
    assert "PF_abs" in stats.columns
    assert "DPF_abs" in stats.columns
    assert stats.average["kW_abs"] == pytest.approx(20.0)


def test_statistics_are_max_min_mean(base_measurements):
    df = base_measurements.copy()
    apply_polarity_and_reactive_power_handling(df)
    stats = calculate_statistics(df)
    assert stats.maximum["kW"] == 30.0
    assert stats.minimum["kW"] == 10.0
    assert stats.average["kW"] == 20.0


def test_empty_supported_measurement_set_returns_empty_series():
    stats = calculate_statistics(pd.DataFrame({"Time": ["12:00"]}))
    assert stats.columns == ()
    assert stats.maximum.empty
    assert stats.minimum.empty
    assert stats.average.empty


def test_harmonic_detail_threshold_is_strictly_greater_than_10(base_measurements):
    df = base_measurements.copy()
    df["A %THD RMS"] = [10.0, 10.0, 10.0]
    assert not should_create_harmonic_detail_charts(calculate_statistics(df))

    df["A %THD RMS"] = [10.1, 10.1, 10.1]
    assert should_create_harmonic_detail_charts(calculate_statistics(df))
