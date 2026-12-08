"""Create a blank Excel analysis template from the TechPhile retail CSV."""
import argparse
from pathlib import Path
import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill
from openpyxl.utils.dataframe import dataframe_to_rows

REQUIRED_COLUMNS = [
    "Sale_ID", "Order_ID", "Sale_Date", "Region", "Store", "Product_ID",
    "Product", "Category", "Units_Sold", "Unit_Price_INR", "Discount_Pct",
    "Unit_Cost_INR",
]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True, help="Path to the student sales CSV")
    parser.add_argument("--output", default="retail_analysis_template.xlsx")
    args = parser.parse_args()

    source = Path(args.input)
    if not source.exists():
        raise SystemExit(f"Input file not found: {source}")

    data = pd.read_csv(source)
    missing = [column for column in REQUIRED_COLUMNS if column not in data.columns]
    if missing:
        raise SystemExit("CSV is missing required columns: " + ", ".join(missing))

    workbook = Workbook()
    raw = workbook.active
    raw.title = "Raw_Data"
    for row in dataframe_to_rows(data, index=False, header=True):
        raw.append(row)
    raw.freeze_panes = "A2"
    raw.auto_filter.ref = raw.dimensions

    for cell in raw[1]:
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill("solid", fgColor="244062")

    log = workbook.create_sheet("Cleaning_Log")
    log.append(["Issue", "Rows affected", "Decision", "Reason / evidence"])
    log.append(["Missing values", "", "", ""])
    log.append(["Duplicate sale-line IDs", "", "", ""])
    log.append(["Invalid quantities", "", "", ""])
    log.append(["Invalid dates or numeric values", "", "", ""])
    log.freeze_panes = "A2"

    checklist = workbook.create_sheet("Analysis_Checklist")
    for item in [
        ["Deliverable", "Status", "Evidence / notes"],
        ["Data grain and data dictionary reviewed", "", ""],
        ["Raw data preserved", "", ""],
        ["Cleaning rules documented", "", ""],
        ["Calculated fields validated", "", ""],
        ["KPI summary completed", "", ""],
        ["Product and region analysis completed", "", ""],
        ["Monthly trend analysis completed", "", ""],
        ["Dashboard and filters completed", "", ""],
        ["Findings and recommendations written", "", ""],
    ]:
        checklist.append(item)
    checklist.freeze_panes = "A2"

    for sheet in workbook.worksheets:
        for column in sheet.columns:
            letter = column[0].column_letter
            sheet.column_dimensions[letter].width = min(
                max(max(len(str(cell.value or "")) for cell in column) + 2, 14), 34
            )

    workbook.save(args.output)
    print(f"Created starter workbook: {args.output}")


if __name__ == "__main__":
    main()
