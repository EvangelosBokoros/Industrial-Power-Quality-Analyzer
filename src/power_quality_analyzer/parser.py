"""CSV ingestion behavior preserved from the original Analyzer.exe source."""

from __future__ import annotations

import csv
import re
from pathlib import Path

import pandas as pd


def detect_delimiter(file_path: str | Path) -> str:
    """Detect comma or semicolon delimiter using the original two-stage logic."""
    with open(file_path, "r", encoding="utf-8-sig", newline="") as handle:
        for _ in range(20):
            line = handle.readline()
            if not line:
                break
            line = line.strip()
            if line:
                commas = line.count(",")
                semis = line.count(";")
                if semis > commas:
                    return ";"
                if commas > semis:
                    return ","
                break

    with open(file_path, "r", encoding="utf-8-sig", newline="") as handle:
        sample = handle.read(4096)
        try:
            dialect = csv.Sniffer().sniff(sample)
            return dialect.delimiter
        except csv.Error:
            print("⚠️ Could not determine delimiter, defaulting to comma (,)")
            return ","


def read_measurement_csv(file_path: str | Path) -> pd.DataFrame:
    """Read a recorder CSV without rewriting the source file."""
    delimiter = detect_delimiter(file_path)
    decimal_char = "," if delimiter == ";" else "."
    df = pd.read_csv(
        file_path,
        sep=delimiter,
        decimal=decimal_char,
        engine="python",
        encoding="utf-8-sig",
    )
    df.columns = df.columns.str.strip()
    return df


def extract_multiplier(file_path: str | Path) -> float | None:
    """Extract a trailing X-number multiplier exactly as the active version does."""
    text = str(file_path)
    base = text.split("/")[-1].split("\\")[-1].rsplit(".", 1)[0]
    match = re.search(r"X(\d+(?:[.,]\d+)?)$", base, flags=re.IGNORECASE)
    if not match:
        return None
    raw_multiplier = match.group(1).replace(",", ".")
    return float(raw_multiplier)
