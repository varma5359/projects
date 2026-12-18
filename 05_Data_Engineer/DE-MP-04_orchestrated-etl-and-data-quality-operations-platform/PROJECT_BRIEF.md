# DE-MP-04 — Orchestrated ETL and Data Quality Operations Platform

**Simulated client:** BluePeak Logistics Network | **Sponsor:** Operations Director | **Technical owner:** Data Operations Lead

## Business problem
BluePeak receives daily shipment, depot, carrier and delivery files. Failures are discovered late; manual reruns create duplicates. Missing carrier files can still allow downstream reports to publish incomplete results. Build an orchestrated ETL platform with dependencies, freshness/completeness checks, safe publication, controlled backfills and operational evidence.

**In scope:** workflow orchestration, parameterized tasks, dependencies, retries, file readiness, quality gates, run metadata, alert simulation, backfill and runbooks. **Out of scope:** real customer notification, paid monitoring and production SLA claims.

## Inputs and contracts
Use synthetic daily feeds.

| Feed | Grain | Minimum fields | Cadence |
|---|---|---|---|
| shipments | One row per shipment | shipment_id, order_ref, depot_id, carrier_id, created_at, promised_at, status | Daily |
| tracking_events | One row per tracking event | event_id, shipment_id, event_type, event_at, source | Daily; late arrivals |
| depots | One row per depot | depot_id, depot_name, region, active_flag, updated_at | Daily/changed |
| carriers | One row per carrier | carrier_id, carrier_name, service_level, active_flag, updated_at | Daily/changed |

Define file naming, deadline, encoding, delimiter, schema version, timezone and completeness. Include missing, empty, late, duplicate and malformed scenarios.

## DAG and task design
Build an Airflow DAG (or curriculum-approved local orchestrator if Airflow is not yet taught) with tasks:
1. check_source_readiness — verify required inputs and freshness.
2. register_batch — create run metadata and source manifest.
3. ingest_raw — immutable landing and checksum.
4. validate_schema — contract checks.
5. clean_and_standardize — types, timestamps, identifiers and duplicates.
6. run_quality_checks — keys, relationships, accepted values and completeness.
7. build_curated_tables — publish only after quality gates.
8. reconcile_batch — input/accepted/rejected counts and key totals.
9. publish_success — mark batch available and advance watermark.
10. notify_status — simulate alert with run ID, failed task and action.

Declare dependencies and task ownership. Downstream publication must not run when required input is missing or a blocking check fails.

## Quality rules and metadata
Require unique shipment_id/event_id at declared grain, non-null keys/timestamps, valid status/event_type, valid shipment references under late-arrival policy, promised_at >= created_at, no duplicate business events, source-specific freshness, and reconciliation: input = accepted + quarantined + explicitly filtered.

Persist run_id, dag_id, logical_date, attempt, source batch, task status, start/end, row counts, quality result, watermark and error category. Separate warning from blocking checks with thresholds and owners.

## Recovery and backfill
Retry transient network/storage failures with bounded delay. Fail fast for schema incompatibility, invalid credentials and deterministic data errors. Tasks must be idempotent or write to run-scoped staging. Advance watermarks only after publication and reconciliation. Backfills require date-range validation, dry-run preview, concurrency limit and audit record. Reprocess failed logical dates without duplicate curated rows. Provide manual recovery steps.

## Repository structure
- dags/: DAG definitions and schedules
- config/: sources, quality rules and alerts
- src/ingestion, validation, transformations, quality, publishing and notifications
- sql/: control tables and curated models
- data/sample and data/quarantine
- tests/unit, tests/dag, tests/integration and tests/fixtures
- reports/run-history, reports/quality and reports/backfill
- docs/: architecture, quality catalog, runbook and incident playbook

Suggested functions: source_is_ready, register_pipeline_run, validate_input_manifest, execute_quality_suite, publish_curated_batch, reconcile_row_counts, advance_source_watermark and build_failure_alert.

## Service objectives and observability
Set local objectives, such as batch readiness by an agreed deadline, no publication when blocking checks fail and recoverable reruns for a selected logical date. These are project targets, not verified production SLAs. Capture task duration, retries, failure category, freshness lag, row counts, rejected percentage and backfill status. Do not expose secrets in logs.

## Acceptance criteria
1. Dependencies prevent downstream tasks before required upstream success.
2. Missing/late input is detected and enters a clear failed or waiting state.
3. Blocking quality failures stop publication; warnings remain visible.
4. Transient failures retry within bounds; permanent failures do not loop.
5. Reruns/backfills do not duplicate curated rows.
6. Watermarks advance only after publish and reconciliation.
7. Every run has auditable task status, counts, errors and operator guidance.
8. Tests cover dependency order, missing/stale files, schema break, quality failure, retry, rerun and backfill.

## Required evidence and change request
Submit DAG graph, source contract, quality catalog with severity/threshold/owner, run history, simulated alert, failure/recovery walkthrough, backfill report, tests and runbook.

**Change request:** A depot feed arrives six hours late and operations requests same-day reporting. Propose an expiring freshness exception, affected-report visibility, approval owner, backfill plan and tests. Do not globally weaken freshness checks.

**Interview topics:** DAG dependencies, logical date vs execution time, retries vs reruns, idempotency, backfill safety, quality gates, watermarks, alert fatigue and incident runbooks.

## Resume integrity
This is an independent simulated portfolio assignment. Do not claim production Airflow or real operational SLAs unless implemented and verified.

## Implementation blueprint — orchestration, recovery and data operations

Translate the workflow into a dependency graph with explicit schedules, data intervals, inputs, outputs and owners. Build reusable tasks for extraction, validation, transformation, quality gates, publication and notification; keep business logic outside DAG definitions. Record run ID, logical date, attempt, watermark, row counts and task status. Retry only transient failures; quality failures must block downstream publication. Implement backfill, catchup policy, concurrency limits, safe reruns and actionable alerts.

Implement extract_partition, validate_partition, transform_partition, publish_partition, record_task_audit, evaluate_quality_gate, build_backfill_plan and notify_failure. DAG definitions should compose these functions rather than contain large inline transformations.

Inject upstream delay, timeout, worker restart, transient database outage, permanent schema failure, partial publication, duplicate schedule and overlapping backfill. Prove idempotent recovery and prevent downstream use of incomplete outputs.

Evidence: DAG graph, task contracts, data-interval explanation, audit rows, alert payload, failed-run recovery, backfill report, quality-gate results and test output.
