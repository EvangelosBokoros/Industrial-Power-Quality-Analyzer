from __future__ import annotations

from pathlib import Path

import pytest

from power_quality_analyzer.service import process_csv


def test_process_csv_applies_filename_multiplier(tmp_path: Path):
    path = tmp_path / "recordingX2.csv"
    path.write_text(
        "Status,Date,Time,kW,kVA,kVAR,PF,DPF,A RMS\n"
        ",01/01/24,12:00:00,10,12,-4,0.8,0.81,20\n",
        encoding="utf-8",
    )
    result = process_csv(path, emit_messages=False)
    assert result.multiplier == 2.0
    assert result.dataframe.loc[0, "kW"] == 20.0
    assert result.dataframe.loc[0, "A RMS"] == 40.0
    assert result.dataframe.loc[0, "kVAR_abs"] == 8.0


def test_process_csv_preserves_no_multiplier_case(tmp_path: Path):
    path = tmp_path / "recording.csv"
    path.write_text(
        "Status,Date,Time,kW,kVA,kVAR,PF,DPF,A RMS\n"
        ",01/01/24,12:00:00,10,12,-4,0.8,0.81,20\n",
        encoding="utf-8",
    )
    result = process_csv(path, emit_messages=False)
    assert result.multiplier is None
    assert result.dataframe.loc[0, "kW"] == 10.0
