FIELDS = [
    ("Sale_ID", "Line key", "Text", "S0001", "Unique, first occurrence wins", "Deduplication"),
    ("Order_ID", "Basket key", "Text", "O0001", "May repeat", "Orders and AOV"),
    ("Sale_Date", "Order_Date", "ISO date", "2025-01-08", "Valid yyyy-mm-dd, all dates", "Period"),
    ("Region", "Sales territory", "Text", "North", "Reference mapping", "Region"),
    ("Store", "Store ID", "Text", "N-01", "Optional, any code", "Trace only"),
    ("Product_ID", "Product key", "Text", "P106", "Products reference", "Product"),
    ("Product", "Product name", "Text", "Wireless Mouse", "Must match ID", "Product"),
    ("Category", "Product family", "Text", "Electronics", "Mapped and matched to ID", "Category"),
    ("Units_Sold", "Quantity", "Integer", "4", "Positive", "Units, revenue, cost"),
    ("Unit_Price_INR", "Price per unit", "Decimal", "730", "Zero or more", "Gross"),
    ("Discount_Pct", "Discount fraction", "Decimal", "0.05", "0 to 1 inclusive", "Discount"),
    ("Unit_Cost_INR", "Cost at sale", "Decimal", "430", "Zero or more", "COGS"),
    ("Channel", "Optional extension", "Text", "Online", "Blank means unreported", "Channel"),
    ("Order_Status", "Optional extension", "Text", "Completed", "Blank assumes completed", "Eligibility"),
    ("Return_Flag", "Optional full return", "Text", "Yes", "Blank, yes/no, true/false, 1/0", "Refund")
]

METRICS = [
    ("Net sales", "Net", "Gross less discounts and full refunds"),
    ("Gross profit", "Profit", "Net less COGS, before operating expenses"),
    ("Gross margin", "IFERROR(B3/B2,0)", "Total gross profit / net sales"),
    ("Orders", 'COUNTIF(Order_Count!B:B,">0")', "Distinct orders with retained units"),
    ("AOV", "IFERROR(B2/B5,0)", "Net sales / distinct eligible orders"),
    ("Units sold", "Units", "Retained quantity"),
    ("Gross sales", "Gross", "Quantity x unit price before returns"),
    ("Discounts", "Discount", "Gross x discount fraction per line"),
    ("COGS", "COGS", "Retained quantity x unit cost"),
    ("Discount rate", "IFERROR(B9/B8,0)", "Total discount / gross sales"),
    ("Refunds", "Refund", "Full discounted value on returned lines"),
    ("Return rate", 'IF(OR(B14>0,B15=0),"N/A",B16/B15)', "Returned / shipped units when status known"),
    ("Assumed lines", "AssumedLines", "Missing status, treated as completed"),
    ("Shipped units", "Units_Sold", "Includes returned units"),
    ("Returned units", "ReturnedUnits", "Full-line returns only")
]

GUIDE = [
    "Northstar Retail Group   /   Weekly commercial review",
    "Use Dashboard to compare retained sales and gross profit. Monetary amounts are in INR.",
    "Append line records inside RawSales on Raw_Data. Use ISO date text. Leave the original CSV unchanged.",
    "Update Reference for new codes. Each product code and each mapping within a kind must be unique.",
    "Clear slicers. Use Data > Refresh All, wait for queries, then refresh a PivotTable on Pivot_Analysis.",
    "Verify zero differences on Reconciliation before sharing. Review exclusions and update the written summary.",
    "All dates are local Indian business dates. The refresh timestamp uses the computer clock.",
    "Missing channel stays unreported. Missing status assumes completed. No return history was supplied.",
    "Cancelled, pending and unknown statuses are excluded. Full returns reverse sales, cost and units.",
    "Order IDs span dates and stores. Confirm their scope before using basket metrics for decisions.",
    "KPI_Calculations follows slicers. Grouped query sheets and Management_Summary show the full extract.",
    "Rates and AOV with zero denominator display zero on cards. Blank grouped ratios are undefined.",
    "Finance owns amounts and rates. Operations owns orders and units. Required fields are nonblank unless marked optional.",
    "Hand checks   /   S0001   4 x 730 - 146 = 2,774 net. Cost 1,720. Profit 1,054.",
    "S0002   7 x 1,670 - 1,169 = 10,521 net. Cost 7,560. Profit 2,961. Both lines count as one order."
]
