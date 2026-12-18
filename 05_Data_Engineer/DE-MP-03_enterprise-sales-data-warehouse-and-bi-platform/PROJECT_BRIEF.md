# DE-MP-03 — Enterprise Sales Data Warehouse and BI Platform

**Simulated client:** Meridian Wholesale Distribution | **Sponsor:** Finance Controller | **Technical owner:** Analytics Engineering Lead

## Business problem
Sales reports disagree because order headers, order lines, returns and customer records are joined at different grains. Finance needs auditable net sales; commercial teams need historical customer, product and territory analysis. Build a dimensional warehouse with declared grain, conformed dimensions, historical tracking, incremental ELT and source reconciliation.

**In scope:** source profiling, staging, dimensional design, SQL transformations, SCD handling, incremental loads, data tests, reconciliation and BI-ready marts. **Out of scope:** predictive modeling, dashboard design as main deliverable and accounting system replacement.

## Source entities and grain
Use synthetic/licensed data.

| Table | Grain | Key fields |
|---|---|---|
| customers | One row per customer version | customer_id, safe_label, segment, region_code, created_at, updated_at |
| orders | One row per order | order_id, customer_id, order_date, order_status, currency |
| order_lines | One row per order line | order_id, line_id, product_id, quantity, unit_price, line_discount |
| products | One row per product version | product_id, sku, product_name, category, valid_from, updated_at |
| returns | One row per returned line/event | return_id, order_id, line_id, return_date, quantity, refund_amount, reason |
| sales_reps | One row per rep version | rep_id, territory_id, manager_id, valid_from, updated_at |

Document keys, foreign keys, timezone, currency precision and status codes. Profile duplicate keys, orphan lines, invalid quantities, null dates and return quantities exceeding sold quantities.

## Dimensional model
Declare and justify each grain:
- fact_sales_line: one row per order_id + line_id; date, customer/product/rep surrogate keys, quantity, gross, discount, net amount, currency and lineage.
- fact_return_line: one row per return line; link to original sales line and return date; preserve partial returns.
- dim_customer: SCD Type 2 for historical segment/region; effective_from, effective_to and is_current.
- dim_product: state whether category/name history uses Type 1 or Type 2 and justify.
- dim_date: calendar date, week, month, quarter and fiscal period.
- dim_sales_rep / dim_territory only if required.

Never join order headers, lines and returns in a raw many-to-many query that multiplies sales. Resolve surrogate keys using effective-date ranges. Define unknown-member handling for late/unmatched dimensions.

## KPI definitions
- Gross sales = sum(quantity × unit_price) for eligible sales lines.
- Discount = sum(line_discount) using documented line-level semantics.
- Net sales before returns = gross sales − discounts.
- Net sales after returns = net sales before returns − eligible refund amount.
- Units sold and units returned are reported separately.
- Average order value = eligible order-level net sales / eligible order count; aggregate at order grain first.
- Customer sales follows a documented historical attribution policy.

Define cancelled, pending, partially fulfilled and refunded treatment. Do not mix currencies without a conversion table and rate date. Reconcile source order-line totals to sales facts and return totals to return facts.

## Repository structure and implementation
- docs/: requirements, source profiling, data dictionary, grain/KPI definitions, architecture and decisions
- sql/ddl, sql/staging, sql/dimensions, sql/facts, sql/marts and sql/tests
- data/raw and data/sample; pipelines/; tests/fixtures and tests/integration; reports/
- Suggested SQL units: load_stg_orders, load_dim_customer_scd2, load_dim_product, load_fact_sales_line, load_fact_return_line, build_sales_mart and reconcile_sales_totals.

Track a source watermark/change sequence per entity. Process late facts/dimensions with a documented lookback or re-key strategy. Make merges rerunnable. Expire and insert SCD2 rows transactionally; enforce one current row per natural key and non-overlapping effective intervals. Preserve source IDs and batch IDs. Handle deleted/inactive records explicitly.

## Acceptance criteria
1. Every fact has written grain and documented keys.
2. Dimension natural keys are unique under current/history rules.
3. SCD2 changes create a new version and close the prior version correctly.
4. Facts resolve to the dimension version valid on event date, or an explicit unknown member.
5. Sales and returns reconcile within documented rounding tolerance.
6. AOV/customer metrics use correct grain without fan-out.
7. Incremental reruns create no duplicate facts or overlapping dimension intervals.
8. Tests cover orphan lines, duplicate keys, partial returns, cancellation, late dimensions, currency mismatch and historical changes.

## Required evidence and change request
Submit ERD/star schema, grain declaration, source-to-target mapping, dictionary, DDL, SQL transformations, KPI definitions, reconciliation output, tests and query examples.

**Change request:** Finance excludes shipping fees from net sales and recognizes refunds on refund date rather than order date. Document semantic impact, fact/mart changes, historical restatement decision and regression tests.

**Interview topics:** fact grain, additive/semi-additive measures, conformed dimensions, surrogate keys, SCD1 vs SCD2, late facts, fan-out, incremental merge and financial reconciliation.

## Resume integrity
This is an independent simulated portfolio project. Claim only implemented components and measured results; it is not a real finance system or client engagement.

## Implementation blueprint — dimensional correctness and financial reconciliation

Profile order headers, order lines, customers, products, returns and territory snapshots. Publish each source grain and candidate key. Build staging with source identifiers and load metadata, then design dimensional facts/dimensions before analytical joins. Declare sales-line and return-line grains; implement surrogate keys, unknown members, late-arriving dimensions and an explicit SCD Type 1/2 policy. Build incremental SQL merges and reconcile order totals, line totals, discounts, returns and net sales. Explicitly define tax, shipping, cancellations and partial-refund treatment.

Provide versioned DDL, staging SQL, dimension/fact loads, SCD merge logic, reconciliation queries and marts. Implement load_dimension, resolve_surrogate_key, load_fact_sales_line, load_fact_return_line and reconcile_financial_totals.

Test duplicate orders, multiple lines, one-to-many join fan-out, partial returns, late customer updates, product history changes, missing dimension keys, cancelled orders and repeated loads. Include a deliberately incorrect join and a test that detects inflated revenue.

Evidence: ERD/star schema, source-to-target map, SCD history, SQL test output, financial reconciliation, KPI definitions and sample BI queries.

## Experience-level implementation pathway (0–3 years)

### 0–1 years — build the core data path
Implement the documented source contract and one complete ingestion/transformation path. Preserve raw inputs, declare row grain and keys, apply the specified schema/quality rules, publish the required target output and demonstrate a successful run using synthetic or permitted data. Explain what each stage receives and produces.

### 1–2 years — make processing reliable and repeatable
Complete the required sources, transformations and orchestration. Add idempotent processing where required, explicit schema validation, source-to-target reconciliation, repeatable tests, run metadata and documented handling for duplicates, late or malformed records. Demonstrate rerun and recovery behaviour.

### 2–3 years — strengthen operations and scale characteristics
Within the same pipeline scope, improve observability, data freshness/completeness checks, safe backfills, failure isolation, lineage, partition/query performance and recovery procedures. Record measured trade-offs and limits. Do not introduce additional infrastructure or a new streaming/cloud stack unless the existing project already requires it.

### Technology tiers
- **Core:** source, processing, storage, orchestration and query technologies explicitly named as required in this brief.
- **Supporting:** named tools for local development, testing, monitoring, documentation and data inspection.
- **Optional stretch:** explicitly optional/advanced components only; not a prerequisite for the baseline pipeline.
- Preserve the original architecture and technology intent. A more advanced level improves reliability and operability of the same pipeline rather than changing its purpose.