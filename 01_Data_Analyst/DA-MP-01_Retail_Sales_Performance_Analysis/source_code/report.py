from dashboard import dashboard, banner, NAVY
from notes import GUIDE, FIELDS


def report(book, sheet, table, root):
    table(sheet("Data_Dictionary"), "Dictionary", [
        ["Source", "Meaning", "Type", "Example", "Rule", "Used in"], *FIELDS])
    summary = (root / "reports/management_summary.md").read_text(encoding="utf-8")
    for name, lines in [("Read_Me", GUIDE), ("Management_Summary", summary.splitlines())]:
        ws = sheet(name)
        ws.Columns("A").ColumnWidth = 116
        for i, text in enumerate(lines, 1):
            cell = ws.Cells(i, 1)
            if i == 1 or text.startswith("#"):
                banner(cell, text.strip("# "), NAVY, 14)
            elif text:
                cell.Value = text.strip("- *")
                cell.WrapText = True
                cell.RowHeight = 16 * (1 + len(text)//85)
                cell.VerticalAlignment = -4108
    cache = dashboard(book, sheet)
    ws = book.Sheets("Reconciliation")
    ws.Range("A7:B7").Value = (("Clear all slicers first", "Difference"),)
    for i, (label, formula) in enumerate([
        ("Clean vs KPI", "SUM(qSalesMetrics[Net])-KPI_Calculations!B2"),
        ("Region vs KPI", 'GETPIVOTDATA("Total Net",Pivot_Analysis!E3)-KPI_Calculations!B2'),
        ("Orders vs KPI", 'IFERROR(ROWS(UNIQUE(FILTER(qSalesMetrics[Order_ID],qSalesMetrics[Units]>0))),0)-KPI_Calculations!B5')
    ], 8):
        ws.Cells(i, 1).Value = label
        ws.Cells(i, 2).Formula2 = "=ROUND(" + formula + ",2)"
    ws.Columns("A:F").AutoFit()
    return cache


def verify(book, cache):
    dash = book.Sheets("Dashboard")
    check = book.Sheets("Reconciliation")
    book.Application.CalculateFull()
    assert "2025" in dash.Range("A2").Value
    assert book.Sheets("Management_Summary").Range("A1").Value.startswith("Northstar")
    print("Dashboard", dash.Range("A4:L4").Value, flush=True)
    print("Reconciled differences", check.Range("B8:B10").Value, flush=True)
    assert dash.Range("A4").Value == 653851.5
    assert dash.Range("C4").Value == 218141.5
    assert dash.Range("G4").Value == 90
    assert dash.Range("K4").Value == 973
    assert check.Range("E2:E4").Value == check.Range("B8:B10").Value == ((0,),)*3
    assert book.Sheets("Rejected").ListObjects(1).ListRows.Count == 8
    for i in range(1, 5):
        slicer = book.SlicerCaches(i)
        assert slicer.PivotTables.Count == 7
        if slicer.SourceName == "Region":
            for item in slicer.SlicerItems:
                if item.Name != "North":
                    item.Selected = False
            book.Application.Calculate()
            assert dash.Range("A4").Value == 187102.5
            slicer.ClearManualFilter()
    book.Application.Calculate()
    assert dash.Range("A4").Value == 653851.5


def append_test(book, cache):
    raw = book.Sheets("Raw_Data").ListObjects(1)
    for i, status in enumerate(["Completed", "Cancelled", "Returned", "Pending"]):
        row = raw.ListRows.Add().Range
        row.NumberFormat = "@"
        row.Value = ((f"T{i}", f"Test{i}", "2026-01-01", "East", "", "P103", "Backpack",
                      "Bags", "2", "100", "0.1", "40", "Online", status, ""),)
    clean = book.Sheets("Clean_Data").ListObjects(1)
    clean.QueryTable.Refresh(False)
    cache.Refresh()
    book.Application.CalculateFull()
    dash = book.Sheets("Dashboard")
    print("After append", clean.ListRows.Count, dash.Range("A4:L4").Value, flush=True)
    assert clean.ListRows.Count == 178
    assert dash.Range("A4").Value == 654031.5
    assert dash.Range("G4").Value == 91
    assert dash.Range("C4").Value == 218241.5
    assert dash.Range("K4").Value == 975
