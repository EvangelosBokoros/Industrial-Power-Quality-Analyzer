"""Constants frozen from the original Analyzer implementation."""

from __future__ import annotations

COLUMNS_TO_SCALE = (
    "kW",
    "kVA",
    "kVAR",
    "A HRMS",
    "A RMS",
    "H1 A rms",
    "H3 A rms",
    "H5 A rms",
    "H7 A rms",
    "H9 A rms",
    "H11 A rms",
    "H13 A rms",
)

DESIRED_STATISTICS_COLUMNS = (
    "kW",
    "kVA",
    "kVAR_abs",
    "PF",
    "DPF",
    "V RMS",
    "V %THD RMS",
    "A RMS",
    "A %THD RMS",
    "A HRMS",
    "H1 A rms",
    "H1 A %rms",
    "H3 A rms",
    "H3 A %rms",
    "H5 A rms",
    "H5 A %rms",
    "H7 A rms",
    "H7 A %rms",
    "H9 A rms",
    "H9 A %rms",
    "H11 A rms",
    "H11 A %rms",
    "H13 A rms",
    "H13 A %rms",
)

HARMONIC_SUMMARY_COLUMNS = (
    "H1 A rms",
    "H1 A %rms",
    "H3 A rms",
    "H3 A %rms",
    "H5 A rms",
    "H5 A %rms",
    "H7 A rms",
    "H7 A %rms",
    "H9 A rms",
    "H9 A %rms",
    "H11 A rms",
    "H11 A %rms",
    "H13 A rms",
    "H13 A %rms",
)

STANDARD_CHARTS = (
    ("kW Over Time", "kW", "kW", 5),
    ("kVAR_abs Over Time", "kVAR_abs", "kVAR_abs", 20),
    ("PF Over Time", "PF", "PF", 35),
    ("A RMS Over Time", "A RMS", "A RMS", 50),
    ("DPF Over Time", "DPF", "DPF", 65),
    ("V RMS Over Time", "V RMS", "V RMS", 80),
    ("V %THD RMS Over Time", "V %THD RMS", "V %THD RMS", 95),
)

ADDITIONAL_HARMONIC_CHART_COLUMNS = (
    "A %THD RMS",
    "A HRMS",
    "H1 A rms",
    "H1 A %rms",
    "H3 A rms",
    "H3 A %rms",
    "H5 A rms",
    "H5 A %rms",
    "H7 A rms",
    "H7 A %rms",
    "H9 A rms",
    "H9 A %rms",
    "H11 A rms",
    "H11 A %rms",
    "H13 A rms",
    "H13 A %rms",
)
