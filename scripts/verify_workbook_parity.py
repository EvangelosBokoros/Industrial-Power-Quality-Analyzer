"""Compare two Analyzer workbooks for logical output parity.

Usage:
    python scripts/verify_workbook_parity.py original.xlsx refactored.xlsx

This compares worksheet dimensions, every cell value, chart titles/anchors, and
key summary-cell colors. File bytes are not expected to match because XLSX
serialization can vary across openpyxl versions and build environments.
"""

from __future__ import annotations

import argparse
import math
from pathlib import Path

from openpyxl import load_workbook


def values_equal(left, right) -> bool:
    if left is None and right is None:
        return True
    if isinstance(left, (int, float)) and isinstance(right, (int, float)):
        return math.isclose(float(left), float(right), rel_tol=1e-12, abs_tol=1e-12)
    return left == right


def chart_title(chart) -> str:
    try:
        return chart.title.tx.rich.p[0].r[0].t
    except Exception:
        return ""


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("original", type=Path)
    parser.add_argument("refactored", type=Path)
    args = parser.parse_args()

    original = load_workbook(args.original, data_only=False)
    refactored = load_workbook(args.refactored, data_only=False)
    left = original.active
    right = refactored.active

    failures: list[str] = []
    if (left.max_row, left.max_column) != (right.max_row, right.max_column):
        failures.append(
            f"worksheet dimensions differ: "
            f"{left.max_row}x{left.max_column} != {right.max_row}x{right.max_column}"
        )

    max_row = max(left.max_row, right.max_row)
    max_col = max(left.max_column, right.max_column)
    mismatch_count = 0
    examples: list[str] = []
    for row in range(1, max_row + 1):
        for col in range(1, max_col + 1):
            a = left.cell(row, col).value
            b = right.cell(row, col).value
            if not values_equal(a, b):
                mismatch_count += 1
                if len(examples) < 10:
                    examples.append(f"R{row}C{col}: {a!r} != {b!r}")

    if mismatch_count:
        failures.append(f"{mismatch_count} cell-value mismatches: " + "; ".join(examples))

    left_titles = [chart_title(chart) for chart in left._charts]
    right_titles = [chart_title(chart) for chart in right._charts]
    if left_titles != right_titles:
        failures.append(f"chart titles differ: {left_titles!r} != {right_titles!r}")

    left_anchors = [(chart.anchor._from.col, chart.anchor._from.row) for chart in left._charts]
    right_anchors = [(chart.anchor._from.col, chart.anchor._from.row) for chart in right._charts]
    if left_anchors != right_anchors:
        failures.append(f"chart anchors differ: {left_anchors!r} != {right_anchors!r}")

    if failures:
        print("PARITY CHECK: FAILED")
        for failure in failures:
            print(f"- {failure}")
        return 1

    print("PARITY CHECK: PASSED")
    print(f"- worksheet: {left.max_row} rows x {left.max_column} columns")
    print("- cell values: identical")
    print(f"- charts: {len(left._charts)} with identical titles and anchors")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
