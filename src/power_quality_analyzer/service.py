"""Headless processing service used by both the GUI and automated tests."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import pandas as pd

from .analysis import StatisticsResult, calculate_statistics
from .parser import extract_multiplier, read_measurement_csv
from .reporting import write_analysis_workbook
from .transformations import apply_multiplier, apply_polarity_and_reactive_power_handling


@dataclass(frozen=True)
class AnalysisResult:
    dataframe: pd.DataFrame
    statistics: StatisticsResult
    multiplier: float | None


def process_csv(input_path: str | Path, *, emit_messages: bool = True) -> AnalysisResult:
    df = read_measurement_csv(input_path)
    multiplier = extract_multiplier(input_path)

    if multiplier is None:
        if emit_messages:
            print("ℹ️ No multiplier detected in file name. Proceeding without scaling.")
    else:
        if emit_messages:
            print(f"🔢 Multiplier detected in file name: {multiplier}")
        df = apply_multiplier(df, multiplier)

    df = apply_polarity_and_reactive_power_handling(df)
    statistics = calculate_statistics(df)
    return AnalysisResult(dataframe=df, statistics=statistics, multiplier=multiplier)


def analyze_to_excel(
    input_path: str | Path,
    output_path: str | Path,
    *,
    emit_messages: bool = True,
) -> AnalysisResult:
    result = process_csv(input_path, emit_messages=emit_messages)
    write_analysis_workbook(result.dataframe, result.statistics, output_path)
    return result
