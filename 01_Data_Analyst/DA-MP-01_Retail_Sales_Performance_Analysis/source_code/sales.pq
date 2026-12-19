// @fxNormalizeText
(value) => if value = null then null else Text.Trim(Text.Clean(Text.From(value)))

// @fxParseBusinessDate
(value, culture) => try Date.FromText(fxNormalizeText(value), [Format="yyyy-MM-dd", Culture=culture]) otherwise null

// @fxMapOrderEligibility
(status, return_flag) =>
if List.Contains({"YES","TRUE","1"}, Text.Upper(fxNormalizeText(return_flag))) then "Returned"
else if status = null or status = "" then "Assumed"
else Record.FieldOrDefault(StatusMap, Text.Upper(status), "Unknown")

// @fxValidateSaleLine
(r) =>
let
    issues = List.RemoveNulls({
        if List.Contains({null,""},r[Sale_ID]) then "Missing:Sale_ID" else null,
        if r[Copy] > 1 then "Duplicate:Sale_ID" else null,
        if List.Contains({null,""},r[Order_ID]) then "Missing:Order_ID" else null,
        if r[Order_Date] = null then "Invalid:Sale_Date" else null,
        if r[Region] = null then "Invalid:Region" else null,
        if r[Channel] = null then "Invalid:Channel" else null,
        if r[Product] = null or r[Product] <> r[Expected] or r[Category] = null or r[Category] <> r[GroupName]
            then "Unmatched:Product_ID" else null,
        if r[Units_Sold] = null or r[Units_Sold] <= 0 or Number.RoundDown(r[Units_Sold]) <> r[Units_Sold]
            then "Invalid:Units_Sold" else null,
        if r[Unit_Price_INR] = null or r[Unit_Price_INR] < 0 then "Invalid:Unit_Price_INR" else null,
        if r[Unit_Cost_INR] = null or r[Unit_Cost_INR] < 0 then "Invalid:Unit_Cost_INR" else null,
        if r[Discount_Pct] = null or r[Discount_Pct] < 0 or r[Discount_Pct] > 1 then "Invalid:Discount_Pct" else null,
        if List.Contains({"Unknown","Pending","Cancelled"},r[Eligibility]) then r[Eligibility] & ":Order_Status" else null
    })
in [Valid=List.IsEmpty(issues), Reason=Text.Combine(issues,"|")]

// @fxCalculateSaleLineMetrics
(r) =>
let
    gross = r[Units_Sold] * r[Unit_Price_INR],
    discount = Number.Round(gross * r[Discount_Pct],2,RoundingMode.AwayFromZero),
    returned = r[Eligibility]="Returned",
    assumed = if r[Eligibility]="Assumed" then 1 else 0,
    refund = if returned then gross-discount else 0,
    net = gross-discount-refund,
    units = if returned then 0 else r[Units_Sold],
    cost = units*r[Unit_Cost_INR]
in [Gross=gross, Discount=discount, Refund=refund, Net=net, Units=units, COGS=cost,
    Profit=net-cost, ReturnedUnits=r[Units_Sold]-units, EligibleOrder=if returned then null else r[Order_ID],
    Month=Date.ToText(r[Order_Date],"yyyy-MM"), AssumedLines=assumed]

// @qRawSales
Excel.CurrentWorkbook(){[Name="RawSales"]}[Content]

// @Mappings
Table.Buffer(Excel.CurrentWorkbook(){[Name="Mappings"]}[Content])

// @fxMap
(kind) => Record.FromList(Table.SelectRows(Mappings, each [Kind]=kind)[Output],
    Table.SelectRows(Mappings, each [Kind]=kind)[Input])

// @StatusMap
fxMap("Status")

// @ProductList
Excel.CurrentWorkbook(){[Name="Products"]}[Content]

// @qStagedSales
let
    raw = Table.AddIndexColumn(qRawSales,"SourceRow",2,1),
    noted = Table.AddColumn(raw,"Trimmed", each [Region]<>fxNormalizeText([Region]) or [Product]<>fxNormalizeText([Product])),
    trimmed = Table.TransformColumns(noted,List.Transform(Table.ColumnNames(qRawSales), each {_,fxNormalizeText})),
    numbers = Table.TransformColumns(trimmed,List.Transform({"Units_Sold","Unit_Price_INR","Unit_Cost_INR","Discount_Pct"},
        each {_,(v)=>try Number.FromText(v,"en-US") otherwise null, type nullable number})),
    dated = Table.AddColumn(numbers,"Order_Date",each fxParseBusinessDate([Sale_Date],"en-IN"),type date),
    regions = fxMap("Region"),
    categories = fxMap("Category"),
    channels = fxMap("Channel"),
    mapped = Table.TransformColumns(dated,{
        {"Region", each Record.FieldOrDefault(regions,Text.Upper(_ ?? ""))},
        {"Category", each Record.FieldOrDefault(categories,Text.Upper(_ ?? ""))},
        {"Channel", each if _=null or _="" then "Unreported" else Record.FieldOrDefault(channels,Text.Upper(_))}
    }),
    status = Table.AddColumn(mapped,"Eligibility",each fxMapOrderEligibility([Order_Status],[Return_Flag])),
    products = ProductList,
    joined = Table.Join(status,"Product_ID",products,"Code",JoinKind.LeftOuter),
    grouped = Table.Group(joined,{"Sale_ID"},{{"Rows",each Table.AddIndexColumn(Table.Sort(_,{"SourceRow"}),"Copy",1,1)}}),
    indexed = Table.Sort(Table.Combine(grouped[Rows]),{"SourceRow"}),
    flags = Table.AddColumn(indexed,"Checks",each fxValidateSaleLine(_))
in Table.ExpandRecordColumn(flags,"Checks",{"Valid","Reason"})

// @qValidSales
Table.SelectRows(qStagedSales,each [Valid])

// @qRejectedSales
Table.SelectRows(qStagedSales,each not [Valid])

// @qSalesMetrics
let
    rows = Table.AddColumn(qValidSales,"Amounts",each fxCalculateSaleLineMetrics(_)),
    fields = {"Gross","Discount","Refund","Net","Units","COGS","Profit","ReturnedUnits","EligibleOrder","Month","AssumedLines"},
    expanded = Table.ExpandRecordColumn(rows,"Amounts",fields),
    clean = Table.SelectColumns(expanded,{"SourceRow","Sale_ID","Order_ID","Order_Date","Region","Store","Channel",
        "Product_ID","Product","Category","Units_Sold","Unit_Price_INR","Discount_Pct","Unit_Cost_INR","Eligibility"} & fields)
in Table.TransformColumnTypes(clean,{{"Order_Date",type date}} & List.Transform(List.FirstN(fields,8),each {_,type number}))

// @fxBuildDataQualityLog
(t) =>
let
    codes = Table.AddColumn(t,"Issue",each List.RemoveNulls(
        (if [Valid] then {} else Text.Split([Reason],"|")) &
        {if [Trimmed] then "Trim:Region/Product" else null,
         if [Eligibility]="Assumed" then "Assumed:Order_Status" else null,
         if [Channel]="Unreported" then "Absent:Channel" else null})),
    flat = Table.ExpandListColumn(codes,"Issue"),
    summary = Table.Group(Table.SelectRows(flat,each [Issue]<>null),{"Issue"},
        {{"Rows",each Table.RowCount(_)},{"Examples",each Text.Combine(List.FirstN([Sale_ID],4),", ")}}),
    decision = Table.AddColumn(summary,"Action",each if Text.StartsWith([Issue],"Trim") then "Trim spaces"
        else if Text.StartsWith([Issue],"Assumed") then "Assume completed"
        else if Text.StartsWith([Issue],"Absent") then "Show unreported" else "Exclude and review")
in Table.SplitColumn(decision,"Issue",Splitter.SplitTextByDelimiter(":"),{"Code","Field"})

// @qDataQualitySummary
fxBuildDataQualityLog(qStagedSales)

// @fxReconcileSales
(raw, clean) =>
let
    staged = Table.Buffer(qStagedSales),
    prepared = Table.Buffer(clean),
    rejected = Table.SelectRows(staged,each not [Valid]),
    value = (t) => List.Sum({0} & List.Transform(Table.ToRecords(t),each
        if [Eligibility]="Returned" then 0 else [Units_Sold]*[Unit_Price_INR] -
        Number.Round([Units_Sold]*[Unit_Price_INR]*[Discount_Pct],2,RoundingMode.AwayFromZero))),
    checks = #table({"Measure","Source","Excluded","Prepared"},{
        {"Rows",Table.RowCount(raw),Table.RowCount(rejected),Table.RowCount(prepared)},
        {"Parsed units",List.Sum(staged[Units_Sold]),List.Sum({0}&rejected[Units_Sold]),List.Sum(prepared[Units_Sold])},
        {"Parsed net INR",value(staged),value(rejected),List.Sum(prepared[Net])}})
in Table.AddColumn(checks,"Difference",each Number.Round([Source]-[Excluded]-[Prepared],2))

// @qReconciliation
Table.AddColumn(fxReconcileSales(qRawSales,qSalesMetrics),"Refreshed",each DateTime.LocalNow(),type datetime)

// @fxGroup
(field) =>
let
    grouped = Table.Group(qSalesMetrics,{field},{
        {"Net",each List.Sum([Net])},{"Profit",each List.Sum([Profit])},
        {"Orders",each List.Count(List.Distinct(List.RemoveNulls([EligibleOrder])))},
        {"DiscountRate",each if List.Sum([Gross])=0 then null else List.Sum([Discount])/List.Sum([Gross])},
        {"ReturnRate",each if List.Contains([Eligibility],"Assumed") then null else List.Sum([ReturnedUnits])/List.Sum([Units_Sold])}}),
    margin = Table.AddColumn(grouped,"Margin",each if [Net]=0 then null else [Profit]/[Net]),
    aov = Table.AddColumn(margin,"AOV",each if [Orders]=0 then null else [Net]/[Orders]),
    sales = Table.AddIndexColumn(Table.Sort(aov,{{"Net",Order.Descending}}),"SalesRank",1),
    profit = Table.AddIndexColumn(Table.Sort(sales,{{"Profit",Order.Descending}}),"ProfitRank",1)
in if field="Month" then Table.Sort(profit,{"Month"}) else profit

// @qKPIByMonth
fxGroup("Month")

// @qKPIByRegion
fxGroup("Region")

// @qKPIByChannel
fxGroup("Channel")

// @qKPIByProduct
fxGroup("Product")

// @qKPIByCategory
fxGroup("Category")
