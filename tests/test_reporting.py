from __future__ import annotations

from pathlib import Path

from openpyxl import load_workbook

from power_quality_analyzer.analysis import calculate_statistics
from power_quality_analyzer.reporting import write_analysis_workbook
from power_quality_analyzer.transformations import apply_polarity_and_reactive_power_handling


def _chart_title(chart) -> str:
    # openpyxl stores chart titles as rich text; this extracts the visible title.
    try:
        return chart.title.tx.rich.p[0].r[0].t
    except Exception:
        return ""


def test_workbook_contains_original_data_and_summary_table(tmp_path: Path, base_measurements):
    df = base_measurements.copy()
    apply_polarity_and_reactive_power_handling(df)
    stats = calculate_statistics(df)
    output = tmp_path / "analysis.xlsx"

    write_analysis_workbook(df, stats, output)

    wb = load_workbook(output)
    ws = wb.active
    start_row = len(df) + 2

    assert ws["A1"].value == "Status"
    assert ws.cell(start_row, 2).value == stats.columns[0]
    assert ws.cell(start_row + 1, 1).value == "Max"
    assert ws.cell(start_row + 2, 1).value == "Min"
    assert ws.cell(start_row + 3, 1).value == "Avg"


def test_standard_chart_titles_and_count_match_original(tmp_path: Path, base_measurements):
    df = base_measurements.copy()
    apply_polarity_and_reactive_power_handling(df)
    stats = calculate_statistics(df)
    output = tmp_path / "analysis.xlsx"
    write_analysis_workbook(df, stats, output)

    ws = load_workbook(output).active
    titles = [_chart_title(chart) for chart in ws._charts]
    assert titles == [
        "kW Over Time",
        "kVAR_abs Over Time",
        "PF Over Time",
        "A RMS Over Time",
        "DPF Over Time",
        "V RMS Over Time",
        "V %THD RMS Over Time",
    ]


def test_no_extra_harmonic_charts_at_or_below_10_percent(tmp_path: Path, base_measurements):
    df = base_measurements.copy()
    df["A %THD RMS"] = [10.0, 10.0, 10.0]
    apply_polarity_and_reactive_power_handling(df)
    output = tmp_path / "analysis.xlsx"
    write_analysis_workbook(df, calculate_statistics(df), output)
    assert len(load_workbook(output).active._charts) == 7


def test_extra_harmonic_charts_are_created_above_10_percent(tmp_path: Path, base_measurements):
    df = base_measurements.copy()
    df["A %THD RMS"] = [11.0, 12.0, 13.0]
    apply_polarity_and_reactive_power_handling(df)
    output = tmp_path / "analysis.xlsx"
    write_analysis_workbook(df, calculate_statistics(df), output)

    ws = load_workbook(output).active
    # Base fixture contains all 16 additional chart columns.
    assert len(ws._charts) == 23
    titles = [_chart_title(chart) for chart in ws._charts]
    assert "A %THD RMS Over Time" in titles
    assert "H13 A %rms Over Time" in titles


def test_average_thd_font_is_green_at_10_and_red_above_10(tmp_path: Path, base_measurements):
    for value, expected_suffix in [(10.0, "00FF00"), (10.1, "FF0000")]:
        df = base_measurements.copy()
        df["A %THD RMS"] = [value, value, value]
        apply_polarity_and_reactive_power_handling(df)
        stats = calculate_statistics(df)
        output = tmp_path / f"analysis_{value}.xlsx"
        write_analysis_workbook(df, stats, output)

        ws = load_workbook(output).active
        start_row = len(df) + 2
        thd_col = 1 + list(stats.columns).index("A %THD RMS") + 1
        color = ws.cell(start_row + 3, thd_col).font.color.rgb
        assert color.endswith(expected_suffix)


def test_harmonic_summary_cells_are_blue(tmp_path: Path, base_measurements):
    df = base_measurements.copy()
    apply_polarity_and_reactive_power_handling(df)
    stats = calculate_statistics(df)
    output = tmp_path / "analysis.xlsx"
    write_analysis_workbook(df, stats, output)

    ws = load_workbook(output).active
    start_row = len(df) + 2
    harmonic_col = 1 + list(stats.columns).index("H1 A rms") + 1
    for row in (start_row + 1, start_row + 2, start_row + 3):
        assert ws.cell(row, harmonic_col).font.color.rgb.endswith("0000FF")
