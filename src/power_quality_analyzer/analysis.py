"""Statistical analysis behavior preserved from the original Analyzer."""

from __future__ import annotations

from dataclasses import dataclass

import pandas as pd

from .constants import DESIRED_STATISTICS_COLUMNS


@dataclass(frozen=True)
class StatisticsResult:
    columns: tuple[str, ...]
    maximum: pd.Series
    minimum: pd.Series
    average: pd.Series


def select_statistics_columns(df: pd.DataFrame) -> tuple[str, ...]:
    columns = [column for column in DESIRED_STATISTICS_COLUMNS if column in df.columns]
    for column in ("kW", "PF", "DPF"):
        absolute_column = f"{column}_abs"
        if absolute_column in df.columns and column in columns:
            columns[columns.index(column)] = absolute_column
    return tuple(columns)


def calculate_statistics(df: pd.DataFrame) -> StatisticsResult:
    columns = select_statistics_columns(df)
    if columns:
        numeric_df = df[list(columns)].apply(pd.to_numeric, errors="coerce")
        maximum = numeric_df.max()
        minimum = numeric_df.min()
        average = numeric_df.mean()
    else:
        maximum = minimum = average = pd.Series(dtype=float)

    return StatisticsResult(
        columns=columns,
        maximum=maximum,
        minimum=minimum,
        average=average,
    )


def should_create_harmonic_detail_charts(statistics: StatisticsResult) -> bool:
    if "A %THD RMS" not in statistics.average.index:
        return False
    value = statistics.average["A %THD RMS"]
    return bool(pd.notna(value) and value > 10)
