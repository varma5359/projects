import csv
from pathlib import Path

import pythoncom

from dashboard import MONEY
from excel import start_excel
from report import append_test, report, verify

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "source_code/workbook/Retail.xlsx"


def sheet(name):
    ws = book.Sheets.Add(pythoncom.Missing, book.Sheets(book.Sheets.Count))
    ws.Name = name
    app.ActiveWindow.DisplayGridlines = False
    return ws


def table(ws, name, rows, col=1):
    cells = ws.Range(ws.Cells(1, col), ws.Cells(len(rows), col + len(rows[0]) - 1))
    cells.NumberFormat = "@"
    cells.Value = tuple(tuple(row) for row in rows)
    obj = ws.ListObjects.Add(1, cells, None, 1)
    obj.Name = name
    obj.TableStyle = "TableStyleMedium2"
    cells.Columns.AutoFit()


def inputs():
    with open(ROOT / "data/raw/sales_data.csv", encoding="utf-8-sig") as file:
        rows = list(csv.reader(file))
    rows[0].extend(["Channel", "Order_Status", "Return_Flag"])
    for row in rows[1:]:
        row.extend(["", "", ""])
    table(sheet("Raw_Data"), "RawSales", rows)
    ref = sheet("Reference")
    mappings = [["Kind", "Input", "Output"]]
    for kind, values in {
        "Region": ["North", "South", "West", "East"],
        "Category": ["Accessories", "Bags", "Electronics", "Stationery"],
        "Channel": ["Online", "Store"],
        "Status": ["Completed", "Cancelled", "Pending", "Returned"]
    }.items():
        mappings.extend([kind, value.upper(), value] for value in values)
    mappings.extend([["Status", "CANCELED", "Cancelled"], ["Channel", "WEB", "Online"]])
    table(ref, "Mappings", mappings)
    table(ref, "Products", [["Code", "Expected", "GroupName"],
          ["P101", "Notebook", "Stationery"], ["P102", "Pen Set", "Stationery"],
          ["P103", "Backpack", "Bags"], ["P104", "Water Bottle", "Accessories"],
          ["P105", "Headphones", "Electronics"], ["P106", "Wireless Mouse", "Electronics"]], 5)
    for block in (ROOT / "source_code/sales.pq").read_text().split("// @")[1:]:
        name, formula = block.split("\n", 1)
        book.Queries.Add(name, formula.strip())


def load(query, name):
    print(query, flush=True)
    ws = sheet(name)
    source = f'OLEDB;Provider=Microsoft.Mashup.OleDb.1;Data Source=$Workbook$;Location={query};Extended Properties=""'
    obj = ws.ListObjects.Add(0, source, None, 1, ws.Range("A1"))
    qt = obj.QueryTable
    qt.CommandType = 2
    qt.CommandText = f"SELECT * FROM [{query}]"
    qt.BackgroundQuery = False
    qt.Refresh(False)
    obj.Name = query
    obj.TableStyle = "TableStyleMedium2"
    ws.UsedRange.Columns.AutoFit()
    return obj


def build():
    inputs()
    clean = load("qSalesMetrics", "Clean_Data")
    assert clean.ListRows.Count == 176
    assert clean.Range.Rows(2).Value[0][18] == 2774
    assert clean.Range.Rows(3).Value[0][21] == 2961
    for query, name in [("qStagedSales", "Staged_Data"), ("qRejectedSales", "Rejected"),
                        ("qDataQualitySummary", "Data_Quality_Log"), ("qReconciliation", "Reconciliation")]:
        load(query, name)
    for field in ["Month", "Region", "Channel", "Category", "Product"]:
        obj = load("qKPIBy" + field, "By_" + field)
        obj.Range.Worksheet.Range("E2:G1000").NumberFormat = "0.00%"
        obj.Range.Worksheet.Range("B2:C1000,H2:H1000").NumberFormat = MONEY
    cache = report(book, sheet, table, ROOT)
    verify(book, cache)
    book.SaveAs(str(OUTPUT), 51)
    append_test(book, cache)


if __name__ == "__main__":
    app = start_excel()
    try:
        app.ScreenUpdating = False
        book = app.Workbooks.Add(-4167)
        book.Sheets(1).Name = "Start"
        build()
    finally:
        app.DisplayAlerts = False
        app.Quit()
