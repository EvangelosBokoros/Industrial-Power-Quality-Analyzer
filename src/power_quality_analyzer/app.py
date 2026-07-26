"""Original Windows file-dialog workflow."""

from __future__ import annotations

from tkinter import Tk, filedialog

from .reporting import write_analysis_workbook
from .service import process_csv


def main() -> None:
    print("📂 Select your CSV file...")

    root = Tk()
    root.withdraw()
    csv_file_path = filedialog.askopenfilename(
        title="Select CSV File",
        filetypes=[("CSV Files", "*.csv")],
    )

    if csv_file_path:
        result = process_csv(csv_file_path, emit_messages=True)

        print("💾 Choose where to save the Excel file...")
        excel_file_path = filedialog.asksaveasfilename(
            title="Save Excel File",
            defaultextension=".xlsx",
            filetypes=[("Excel files", "*.xlsx")],
        )

        if excel_file_path:
            write_analysis_workbook(
                result.dataframe,
                result.statistics,
                excel_file_path,
            )
            print(f"✅ Excel file saved successfully: {excel_file_path}")
        else:
            print("No Excel file selected. Exiting.")
    else:
        print("No CSV file selected. Exiting.")
