from __future__ import annotations

from pathlib import Path

from openpyxl import load_workbook

from power_quality_analyzer.service import analyze_to_excel


def test_end_to_end_csv_to_excel(tmp_path: Path):
    input_path = tmp_path / "recordingX2.csv"
    output_path = tmp_path / "result.xlsx"
    input_path.write_text(
        "Status,Date,Time,kW,kVA,kVAR,PF,DPF,V RMS,V %THD RMS,A RMS,A %THD RMS,A HRMS,H1 A rms,H1 A %rms\n"
        ",01/01/24,12:00:00,-10,12,-4,-0.8,-0.81,400,2,20,9,1,19,95\n"
        ",01/01/24,12:00:10,-20,22,5,-0.9,-0.91,401,3,30,11,2,29,96\n",
        encoding="utf-8",
    )

    result = analyze_to_excel(input_path, output_path, emit_messages=False)

    assert output_path.exists()
    assert result.multiplier == 2.0
    assert result.dataframe["kW_abs"].tolist() == [20.0, 40.0]
    assert result.dataframe["kVAR_abs"].tolist() == [8.0, 10.0]
    wb = load_workbook(output_path)
    assert wb.active.cell(len(result.dataframe) + 5, 1).value == "Avg"
