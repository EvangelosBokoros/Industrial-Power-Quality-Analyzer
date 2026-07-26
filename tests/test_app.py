from __future__ import annotations

from unittest.mock import patch

import pandas as pd

from power_quality_analyzer.app import main
from power_quality_analyzer.analysis import StatisticsResult
from power_quality_analyzer.service import AnalysisResult


def _empty_result() -> AnalysisResult:
    empty = pd.Series(dtype=float)
    return AnalysisResult(
        dataframe=pd.DataFrame(),
        statistics=StatisticsResult((), empty, empty, empty),
        multiplier=None,
    )


def test_cancel_input_prints_original_exit_message(capsys):
    with patch("power_quality_analyzer.app.Tk"), patch(
        "power_quality_analyzer.app.filedialog.askopenfilename", return_value=""
    ):
        main()
    output = capsys.readouterr().out
    assert "📂 Select your CSV file..." in output
    assert "No CSV file selected. Exiting." in output


def test_cancel_output_prints_original_exit_message(capsys):
    fake_root = type("Root", (), {"withdraw": lambda self: None})()
    with patch("power_quality_analyzer.app.Tk", return_value=fake_root), patch(
        "power_quality_analyzer.app.filedialog.askopenfilename", return_value="input.csv"
    ), patch(
        "power_quality_analyzer.app.filedialog.asksaveasfilename", return_value=""
    ), patch("power_quality_analyzer.app.process_csv", return_value=_empty_result()):
        main()
    output = capsys.readouterr().out
    assert "💾 Choose where to save the Excel file..." in output
    assert "No Excel file selected. Exiting." in output
