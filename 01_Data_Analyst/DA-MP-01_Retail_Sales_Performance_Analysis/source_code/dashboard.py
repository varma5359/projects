import pythoncom
from notes import METRICS

NAVY = 0x492916
TEAL = 0x796510
MONEY = '#,##0.00;[Red](#,##0.00);0.00'


def banner(cells, text, color=NAVY, size=12):
    cells.Merge()
    cells.Value = text
    cells.Interior.Color = color
    cells.Font.Color = 0xFFFFFF
    cells.Font.Size = size
    cells.Font.Bold = True
    cells.RowHeight = size + 12


def make_pivot(cache, ws, cell, field, measures):
    pivot = cache.CreatePivotTable(ws.Range(cell), "View" + field)
    if field:
        pivot.PivotFields(field).Orientation = 1
    for measure in measures:
        data = pivot.AddDataField(pivot.PivotFields(measure), "Total " + measure, -4157)
        data.NumberFormat = MONEY
    pivot.TableStyle2 = "PivotStyleMedium9"
    return pivot


def chart(ws, pivot, field, left, top):
    obj = ws.ChartObjects().Add(left, top, 385, 195)
    plot = obj.Chart
    plot.SetSourceData(pivot.TableRange1)
    plot.ChartType = 65 if field == "Month" else 51
    plot.HasTitle = True
    plot.ChartTitle.Text = field + "   /   Net sales and gross profit (INR)"
    plot.ChartTitle.Font.Size = 12
    plot.Legend.Position = -4107
    if plot.PivotLayout is not None:
        plot.ShowAllFieldButtons = False
    for i, color in enumerate([NAVY, TEAL], 1):
        series = plot.SeriesCollection(i)
        series.Format.Fill.ForeColor.RGB = color
        series.Format.Line.ForeColor.RGB = color


def dashboard(book, sheet):
    dash = book.Sheets("Start")
    dash.Name = "Dashboard"
    dash.Activate()
    book.Application.ActiveWindow.DisplayGridlines = False
    dash.Columns("A:L").ColumnWidth = 11.8
    banner(dash.Range("A1:L1"), "  NORTHSTAR    /    Sales and profitability     +     INR", NAVY, 18)
    banner(dash.Range("A2:L2"), "", TEAL, 11)
    dash.Range("A2").Formula = ('="  Source period   "&TEXT(MIN(qSalesMetrics[Order_Date]),"dd mmm yyyy")'
        '&"   to   "&TEXT(MAX(qSalesMetrics[Order_Date]),"dd mmm yyyy")'
        '&"      |      Data refreshed   "&TEXT(INDEX(qReconciliation[Refreshed],1),"dd mmm yyyy hh:mm")')
    analysis = sheet("Pivot_Analysis")
    cache = book.PivotCaches().Create(1, "qSalesMetrics", 6)
    cache.MissingItemsLimit = 0
    fields = ["Month", "Region", "Category", "Product", "Channel"]
    pivots = []
    for field, cell in zip(fields, ["A3", "E3", "I3", "M3", "Q3"]):
        pivots.append(make_pivot(cache, analysis, cell, field, ["Net", "Profit"]))
    orders = make_pivot(cache, sheet("Order_Count"), "A1", "Order_ID", ["Units"])
    orders.ColumnGrand = False
    orders.RowGrand = False
    pivots.append(orders)
    totals = sheet("Totals")
    measures = [key for _, key, _ in METRICS if key.isidentifier()]
    pivots.append(make_pivot(cache, totals, "A1", "", measures))
    analysis.UsedRange.Columns.AutoFit()
    analysis.Columns("A:Q").ColumnWidth = 18
    kpi = sheet("KPI_Calculations")
    kpi.Range("A1:D1").Value = (("Filtered KPI", "Result", "Calculation and scope", "Owner"),)
    kpi.Range("A1:D1").Interior.Color = NAVY
    kpi.Range("A1:D1").Font.Color = 0xFFFFFF
    for i, (label, key, definition) in enumerate(METRICS, 2):
        kpi.Cells(i, 1).Value = label
        formula = f'IFERROR(GETPIVOTDATA("Total {key}",Totals!$A$1),0)' if key.isidentifier() else key
        kpi.Cells(i, 2).Formula = "=" + formula
        fmt = "0.00%" if i in (4, 11, 13) else "#,##0" if i in (5, 7, 14, 15, 16) else MONEY
        kpi.Cells(i, 2).NumberFormat = fmt
        kpi.Cells(i, 3).Value = definition
        kpi.Cells(i, 4).Value = "Operations" if i in (5, 7, 14, 15, 16) else "Finance"
        if i <= 7:
            col = 1 + (i - 2)*2
            for row, title, size, color in [(3, label, 11, TEAL), (4, "", 16, NAVY)]:
                cells = dash.Range(dash.Cells(row, col), dash.Cells(row, col+1))
                banner(cells, title, color, size)
                cells.HorizontalAlignment = -4108
            dash.Cells(4, col).Formula = f"=KPI_Calculations!B{i}"
            dash.Cells(4, col).NumberFormat = fmt
    kpi.Range("F1").Value = "Query refreshed"
    kpi.Range("F2").Formula = "=INDEX(qReconciliation[Refreshed],1)"
    kpi.Range("F2").NumberFormat = "dd mmm yyyy hh:mm"
    kpi.UsedRange.Columns.AutoFit()
    banner(dash.Range("A5:L5"), "", TEAL, 11)
    dash.Range("A5").Formula = ('="  Discount   "&TEXT(KPI_Calculations!B11,"0.00%")'
        '&"      |      Returns   "&IFERROR(TEXT(KPI_Calculations!B13,"0.00%"),"N/A")'
        '&"      |      Missing status assumes completed. Channel is unreported in the supplied extract."')
    dash.Activate()
    top = dash.Range("A6").Top
    for i, field in enumerate(["Month", "Region", "Channel", "Category"]):
        slicer = book.SlicerCaches.Add2(pivots[0], field)
        for pivot in pivots[1:]:
            slicer.PivotTables.AddPivotTable(pivot)
        control = slicer.Slicers.Add(dash, pythoncom.Missing, "Filter" + field, field, top, i*195, 190, 120)
        control.NumberOfColumns = 2 if i == 0 else 1
    for i, field in enumerate(fields):
        chart(dash, pivots[i], field, (i%2)*390, top+124+(i//2)*200)
    banner(dash.Range("G43:L43"), "  Reading the report", NAVY)
    dash.Range("G44:L49").Merge()
    dash.Range("G44").WrapText = True
    dash.Range("G44").Value = ("Use the slicers to filter all charts and cards. Clear filters before checking "
        "Reconciliation. See By_Product for full-period ranks and Management_Summary for review priorities.")
    book.Application.ActiveWindow.Zoom = 85
    return cache
