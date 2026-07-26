from __future__ import annotations

from pathlib import Path

import pytest

from power_quality_analyzer.parser import detect_delimiter, extract_multiplier, read_measurement_csv


def test_detects_comma_delimiter(tmp_path: Path):
    path = tmp_path / "recording.csv"
    path.write_text("Date,Time,kW\n01/01/24,12:00:00,1.5\n", encoding="utf-8")
    assert detect_delimiter(path) == ","


def test_detects_semicolon_delimiter_and_decimal_comma(tmp_path: Path):
    path = tmp_path / "recording.csv"
    path.write_text("Date;Time;kW\n01/01/24;12:00:00;1,5\n", encoding="utf-8")
    assert detect_delimiter(path) == ";"
    df = read_measurement_csv(path)
    assert df.loc[0, "kW"] == pytest.approx(1.5)


def test_headers_are_stripped(tmp_path: Path):
    path = tmp_path / "recording.csv"
    path.write_text(" Date , Time , kW \n01/01/24,12:00:00,1.5\n", encoding="utf-8")
    df = read_measurement_csv(path)
    assert list(df.columns) == ["Date", "Time", "kW"]


@pytest.mark.parametrize(
    ("filename", "expected"),
    [
        ("recordingX4.csv", 4.0),
        ("recordingx4.csv", 4.0),
        ("recordingX1.6.csv", 1.6),
        ("recordingX4,5.csv", 4.5),
        ("recording.csv", None),
        ("recordingX4_extra.csv", None),
    ],
)
def test_multiplier_filename_rule(filename: str, expected: float | None):
    assert extract_multiplier(filename) == expected
