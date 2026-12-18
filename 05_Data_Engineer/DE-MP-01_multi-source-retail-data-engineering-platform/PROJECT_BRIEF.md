# DE-MP-01 — Multi-Source Retail Data Engineering Platform

**Simulated client:** Northstar Retail Group  
**Business sponsor:** Head of Retail Operations | **Technical owner:** Data Platform Lead

## Business problem

Northstar consolidates point-of-sale exports, e-commerce orders, product APIs and store databases manually. Product identifiers, timestamps and order statuses differ across sources. Late files and changed API fields create incomplete reports.

Build a repeatable ingestion-to-warehouse platform that preserves source data, validates contracts, standardizes records, publishes curated tables and accounts for every source row.

**In scope:** CSV/API/relational ingestion, incremental loads, schema contracts, raw/standardized/curated layers, dimensional outputs, orchestration, quality checks, reconciliation, monitoring and runbook.  
**Out of scope:** forecasting, real payment processing, production credentials and real retailer systems.

## Source contracts

Use synthetic or permitted public data. Keep raw extracts immutable.

| Source | Grain | Required fields | Load pattern |
|---|---|---|---|
| POS CSV | One row per sold line | transaction_id, line_id, store_id, product_code, sold_at, quantity, unit_price, discount_amount, currency | Daily file; late file possible |
| E-commerce API | One row per order line | order_id, line_id, customer_id, sku, ordered_at, quantity, unit_price, order_status, updated_at | Pagination + updated_at watermark |
| Product API | One row per product version | sku, product_name, category, brand, active_flag, updated_at | Incremental |
| Operations DB | One row per store | store_id, store_name, region, timezone, active_flag, updated_at | Incremental |

Define types, nullability, keys, timezone, currency precision and allowed status values in version-controlled contracts. POS transaction IDs may not be globally unique; define composite keys explicitly.

## Required architecture

Source adapters → immutable raw landing → contract validation → standardization → deduplication and quarantine → curated warehouse tables → reconciliation and quality report.

- Store source, extraction timestamp, batch ID, watermark and schema version for every batch.
- Support full initial load and repeatable incremental loads. Advance watermarks only after successful publication.
- Make rerunning the same batch idempotent.
- Preserve rejected rows with reason codes and lineage; never silently drop records.
- Detect added, removed and type-changed columns. Compatible additions follow a policy; breaking changes stop publication.
- Reconcile input rows to accepted, rejected and intentionally filtered rows.

## Data model and business rules

Publish at minimum:
- dim_product: one current row per SKU; state whether history is tracked.
- dim_store: one row per store, including region and timezone.
- dim_customer: only if supplied; minimize personal fields.
- fact_sales_line: one row per source sales/order line after documented deduplication.
- fact_inventory_snapshot: one row per SKU/store/snapshot date if inventory is included.
- pipeline_batch_audit: one row per source/batch/run.

Declare fact grain before joins. Never join order headers to multiple line-level tables in a way that multiplies sales. Define gross sales, discount, net sales, quantity and currency rules. Refunds and cancellations must not be counted as positive completed sales.

## Recommended repository structure

- config/: source endpoints, paths, contracts and load rules
- contracts/: versioned schemas and accepted values
- src/ingestion/: CSV, API and relational adapters
- src/validation/: schema and business-rule checks
- src/transformation/: standardization, keys, dimensions and facts
- src/loading/: idempotent merge and publish
- src/orchestration/: DAG or local scheduler entry point
- src/observability/: structured logs, metrics and batch audit
- sql/: DDL, merge and analytical queries
- data/raw, data/quarantine, data/sample
- tests/unit, tests/integration, tests/fixtures
- reports/: reconciliation and run evidence
- docs/: architecture, dictionary, runbook and decisions

Implement small testable functions such as extract_pos_file, fetch_api_page, validate_contract, normalize_retail_record, deduplicate_sales_lines, merge_fact_sales_line, reconcile_batch and commit_watermark. Define typed inputs, outputs and error behavior.

## Operational requirements

Use configuration for paths, endpoints, batch dates and watermarks; keep credentials in environment variables. Logs must include run_id, batch_id, source, stage, row counts and elapsed time. Retry transient API/network failures with bounded exponential backoff; do not retry invalid schemas indefinitely. Handle pagination, rate limits and timeouts. Stage outputs and promote atomically only after required checks pass. Provide a local mode with sample files and a local database; cloud storage is optional.

## Acceptance criteria

1. A clean initial run ingests all configured sources and publishes documented tables.
2. Re-running an identical batch creates no duplicate facts and does not double-count sales.
3. Incremental runs process changed records and capture late arrivals within a stated lookback window.
4. Invalid rows are quarantined with source, batch and reason; raw inputs remain unchanged.
5. A breaking schema change prevents curated publication and produces an actionable error.
6. Reconciliation accounts for every input row.
7. A failed load does not advance its watermark or leave partially published tables.
8. Tests cover duplicate keys, null keys, invalid amounts, pagination, late updates, API failure and replay.

## Required evidence and change request

Submit architecture/data-flow diagram, source-to-target mapping, contracts, data dictionary, SQL DDL, sample inputs/outputs, reconciliation report, test results, structured log examples, runbook and demo. Record actual row counts and timings from your own run.

**Change request:** Add a marketplace feed with a different SKU field and UTC timestamps. Provide impact analysis, contract/config changes, compatibility plan, regression tests and reconciliation. Do not hard-code a one-off source branch.

## Interview topics

Explain idempotency, watermark safety, late-arriving data, schema evolution, lineage, fact grain, atomic publishing, quarantine vs retry and failed-batch recovery.

## Resume integrity

This is an independent simulated portfolio assignment, not paid employment or a real client deployment. Claim only components personally implemented and metrics actually measured.

## Implementation blueprint — production-minded multi-source ingestion

Build sequence: profile each source and publish its owner, grain, key, freshness and expected volume; implement one adapter per source behind a shared interface; land immutable batch-partitioned raw snapshots with manifests; validate against versioned contracts; normalize IDs, timestamps, currencies and statuses through configuration; deduplicate with deterministic survivor rules; publish staged facts/dimensions atomically; advance watermarks only after publication and reconciliation succeed.

Define typed SourceConfig, BatchManifest, ValidationResult, RejectedRecord and LoadResult models. Implement extract, profile_batch, validate_batch, standardize_batch, deduplicate_batch, publish_batch and reconcile_batch with documented inputs, outputs and error behavior.

Failure-injection tests must cover API timeout after pagination begins, repeated file delivery, late update inside/outside lookback, changed source type, missing key, duplicate line ID, invalid amount/currency, database failure during publication and restart after partial work. Prove raw preservation and watermark safety.

Evidence: source-to-target mapping, batch manifest, contract-diff example, quarantine sample, reconciliation report, SQL definitions, tests and runbook. Report only measured local counts/timings.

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