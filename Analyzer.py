"""Compatibility entry point for the Industrial Power Quality Analyzer.

The public refactor keeps the same user-facing workflow as the original
standalone Analyzer.exe: choose a CSV file, process it, then choose where to
save the generated Excel workbook.
"""

from __future__ import annotations

import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent
SRC_DIR = PROJECT_ROOT / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from power_quality_analyzer.app import main  # noqa: E402


if __name__ == "__main__":
    main()
