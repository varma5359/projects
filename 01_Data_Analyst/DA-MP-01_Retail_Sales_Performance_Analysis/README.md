# DA-MP-01 | Retail Sales Performance and Profitability Intelligence

Open [Retail.xlsx](source_code/workbook/Retail.xlsx) in Microsoft Excel for Windows with Power Query. Start on Dashboard, then review the [management summary](reports/management_summary.md). The workbook contains its source tables, queries and cached results. No database, credentials, macros or Python installation are needed to use it.

## Weekly workflow

1. Keep the [original extract](data/raw/sales_data.csv) unchanged. Save a working copy of the workbook. Append new lines to the RawSales table on Raw_Data as text, in the original twelve-column order. Keep dates in yyyy-mm-dd format. For a replacement extract resize the table to remove old rows.
2. Consult Data_Dictionary for the source mapping. Maintain unique product IDs and uppercase lookup keys on Reference. The starting product list comes from consistent ID/name/category combinations in this extract. Confirm changes with merchandising.
3. Clear Dashboard slicers. Choose Data > Refresh All and wait for Queries & Connections to finish. Then right-click any PivotTable on Pivot_Analysis and choose Refresh to update the shared cache. Enable workbook data connections only for trusted files.
4. Check Rejected, Data_Quality_Log and Reconciliation. All differences must be zero with filters cleared. Investigate errors before publishing. Correct the input copy or lookup table and refresh again. If a refresh fails, cached figures may be stale.
5. Filter by month, region, category or channel. Cards and charts follow the same filters. By_Month through By_Product are full-period summaries with descending ranks. Update the written management snapshot separately before distribution.

## Interpretation

- Each Sale_ID identifies a line. Keep the first occurrence in input order and review later copies. The four duplicates here match exactly. Check conflicting corrections with the owner. SourceRow points to Raw_Data at refresh time.
- All valid calendar dates are in scope, interpreted in India local time. The sample ends in December 2025. Refresh time uses the local computer clock. Assume consistent tax treatment and contemporaneous unit costs.
- Discount_Pct uses fractions. Round the line discount to paise, halves away from zero. Reconciliation includes parseable raw amounts even on invalid rows and excludes their contribution separately. Missing quantities have no measurable value. Quality codes can overlap.
- The extract lacks customer IDs, channel, status and returns. Never infer channel from a store code. Three optional columns support future extracts. Order_Status accepts completed, pending, cancelled and returned. A positive Return_Flag denotes a full return on the original line. Do not append separate refund lines. No partial returns are modeled.
- Unreported status assumes completion. Return rate is unavailable for groups with assumed sales. Refunds represent recorded amounts only. Pending and cancelled lines are excluded. Returns reverse net sales, units and cost while preserving gross and discount. Gross profit excludes operating expenses.
- Order_Count groups by Order_ID and counts baskets with positive retained units. Orders can span dates and regions, so subgroup counts are not additive. Confirm the order key before relying on AOV.

## Rebuild and validation

From this folder use Windows, Microsoft 365 desktop Excel, Python 3 and pywin32. Install pywin32 only if missing with `python -m pip install pywin32`. Close Retail.xlsx and run `python -B source_code/build.py`. The build targets the bundled extract and replaces the workbook. Change the Excel executable path in source_code/excel.py if Office is installed elsewhere.

The [Power Query source](source_code/sales.pq) uses one named block per function or query. The builder imports the blocks into Excel. The checks in source_code/report.py use known sample totals, slicer selection and unsaved test rows. Read_Me includes two line calculations. Refer to the [client brief](PROJECT_BRIEF.md) for requirements.
