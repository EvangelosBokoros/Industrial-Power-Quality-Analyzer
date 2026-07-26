"""Excel workbook generation with layout and chart logic matching Analyzer.exe."""

from __future__ import annotations

from pathlib import Path

import pandas as pd
from openpyxl import load_workbook
from openpyxl.chart import LineChart, Reference
from openpyxl.styles import Border, Font, Side

from .analysis import StatisticsResult, should_create_harmonic_detail_charts
from .constants import ADDITIONAL_HARMONIC_CHART_COLUMNS, HARMONIC_SUMMARY_COLUMNS


def _create_chart(
    ws,
    *,
    title: str,
    y_axis_title: str,
    data_col: int,
    chart_position: str,
    data_row_count: int,
    width: int = 30,
    height: int = 7,
) -> None:
    chart = LineChart()
    chart.title = title
    chart.style = 11
    chart.x_axis.title = "Time"
    chart.y_axis.title = y_axis_title
    chart.width = width
    chart.height = height

    data = Reference(
        ws,
        min_col=data_col,
        min_row=1,
        max_col=data_col,
        max_row=data_row_count + 1,
    )
    categories = Reference(
        ws,
        min_col=3,
        min_row=2,
        max_row=data_row_count + 1,
    )
    chart.add_data(data, titles_from_data=True)
    chart.set_categories(categories)
    ws.add_chart(chart, chart_position)


def write_analysis_workbook(
    df: pd.DataFrame,
    statistics: StatisticsResult,
    output_path: str | Path,
) -> None:
    """Write the transformed data, summary table, formatting, and charts."""
    output_path = Path(output_path)
    df.to_excel(output_path, index=False)

    wb = load_workbook(output_path)
    ws = wb.active
    start_row = len(df) + 2

    column_titles = [""] + list(statistics.columns)
    max_row = ["Max"] + statistics.maximum.tolist()
    min_row = ["Min"] + statistics.minimum.tolist()
    avg_row = ["Avg"] + statistics.average.tolist()

    for col_num, column_title in enumerate(column_titles, start=1):
        cell = ws.cell(row=start_row, column=col_num)
        cell.value = column_title
        cell.font = Font(bold=True)

    for i, row_data in enumerate((max_row, min_row, avg_row)):
        for col_num, value in enumerate(row_data, start=1):
            cell = ws.cell(row=start_row + i + 1, column=col_num)
            cell.value = value

            if ws.cell(row=start_row, column=col_num).value in HARMONIC_SUMMARY_COLUMNS:
                cell.font = Font(color="0000FF")

            if (
                ws.cell(row=start_row, column=col_num).value == "A %THD RMS"
                and i == 2
            ):
                try:
                    numeric_value = float(value)
                    cell.font = Font(
                        color="00FF00" if numeric_value <= 10 else "FF0000"
                    )
                except Exception:
                    pass

    thin_border = Border(
        left=Side(style="thin"),
        right=Side(style="thin"),
        top=Side(style="thin"),
        bottom=Side(style="thin"),
    )

    for row in ws.iter_rows(
        min_row=start_row,
        max_row=start_row + 3,
        min_col=1,
        max_col=len(column_titles),
    ):
        for cell in row:
            cell.border = thin_border

    def safe_loc(column_name: str) -> int | None:
        return df.columns.get_loc(column_name) + 1 if column_name in df.columns else None

    standard_charts = (
        ("kW Over Time", "kW", "kW_abs" if "kW_abs" in df.columns else "kW", 5),
        ("kVAR_abs Over Time", "kVAR_abs", "kVAR_abs", 20),
        ("PF Over Time", "PF", "PF_abs" if "PF_abs" in df.columns else "PF", 35),
        ("A RMS Over Time", "A RMS", "A RMS", 50),
        ("DPF Over Time", "DPF", "DPF_abs" if "DPF_abs" in df.columns else "DPF", 65),
        ("V RMS Over Time", "V RMS", "V RMS", 80),
        ("V %THD RMS Over Time", "V %THD RMS", "V %THD RMS", 95),
    )

    for title, ylabel, column_name, row_offset in standard_charts:
        index = safe_loc(column_name)
        if index:
            _create_chart(
                ws,
                title=title,
                y_axis_title=ylabel,
                data_col=index,
                chart_position=f"B{start_row + row_offset}",
                data_row_count=len(df),
            )

    if should_create_harmonic_detail_charts(statistics):
        chart_positions = [
            f"B{start_row + (110 + 15 * i)}"
            for i in range(len(ADDITIONAL_HARMONIC_CHART_COLUMNS))
        ]
        for column_name, chart_position in zip(
            ADDITIONAL_HARMONIC_CHART_COLUMNS,
            chart_positions,
        ):
            index = safe_loc(column_name)
            if index:
                _create_chart(
                    ws,
                    title=f"{column_name} Over Time",
                    y_axis_title=column_name,
                    data_col=index,
                    chart_position=chart_position,
                    data_row_count=len(df),
                )

    wb.save(output_path)
