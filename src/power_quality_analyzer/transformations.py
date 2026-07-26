"""Measurement transformations preserved from the original Analyzer."""

from __future__ import annotations

import pandas as pd

from .constants import COLUMNS_TO_SCALE


def apply_multiplier(df: pd.DataFrame, multiplier: float | None) -> pd.DataFrame:
    """Scale exactly the columns scaled by the original program."""
    if multiplier is None:
        return df

    for column in COLUMNS_TO_SCALE:
        if column in df.columns:
            df[column] = pd.to_numeric(df[column], errors="coerce") * multiplier
    return df


def apply_polarity_and_reactive_power_handling(df: pd.DataFrame) -> pd.DataFrame:
    """Apply the original negative-kW and absolute-kVAR behavior."""
    if "kW" in df.columns:
        if pd.to_numeric(df["kW"], errors="coerce").mean() < 0:
            df["kW_abs"] = pd.to_numeric(df["kW"], errors="coerce").abs()
            if "PF" in df.columns:
                df["PF_abs"] = pd.to_numeric(df["PF"], errors="coerce").abs()
            if "DPF" in df.columns:
                df["DPF_abs"] = pd.to_numeric(df["DPF"], errors="coerce").abs()

    if "kVAR" in df.columns:
        df["kVAR_abs"] = pd.to_numeric(df["kVAR"], errors="coerce").abs()

    return df
