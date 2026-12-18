# DE-MP-02 — Real-Time E-Commerce Event Processing Pipeline

**Simulated client:** CartOrbit Commerce  
**Business sponsor:** Head of Fulfilment | **Technical owner:** Streaming Platform Engineer

## Business problem

CartOrbit's operational dashboard updates from periodic exports. Support agents cannot see payment and shipment changes promptly. Producers retry delivery, events arrive out of order, and consumers restart after downtime.

Build a replayable event pipeline that validates contracts, handles duplicates and late events, routes poison messages safely and produces trustworthy order lifecycle aggregates.

**In scope:** event contracts, producer simulator, Kafka-compatible broker, consumer groups, idempotent processing, event-time windows, dead-letter queue (DLQ), replay, monitoring and runbook.  
**Out of scope:** live payment execution, real customer PII, card data and financial settlement.

## Event contract

Use synthetic JSON events with a common envelope:

| Field | Type and rule |
|---|---|
| event_id | Globally unique UUID; idempotency key |
| event_type | ORDER_CREATED, PAYMENT_AUTHORIZED, PAYMENT_FAILED, ORDER_CANCELLED, SHIPMENT_DISPATCHED, SHIPMENT_DELIVERED |
| event_version | Positive schema version |
| aggregate_id | Order identifier |
| occurred_at | Source event time in UTC |
| produced_at | Broker publication time in UTC |
| producer | Source system |
| correlation_id | Lifecycle trace identifier |
| payload | Validated type-specific object |

Minimum payloads:
- ORDER_CREATED: customer_ref, currency, order_total, line_items with line_id, sku, quantity and unit_price.
- PAYMENT_AUTHORIZED / PAYMENT_FAILED: payment_ref, amount, currency and outcome_code.
- ORDER_CANCELLED: reason_code and cancelled_by.
- SHIPMENT_DISPATCHED / SHIPMENT_DELIVERED: shipment_id, carrier_code, tracking_ref and status.

Define required fields, allowed transitions, decimal precision, timestamp policy and compatibility rules. Never include card numbers or secrets.

## Topic design and flow

Suggested topics: orders.events.v1, payments.events.v1, shipments.events.v1 and orders.events.dlq. Partition by aggregate_id to preserve per-order ordering as far as broker guarantees allow. Explain retention, replication and key choice.

Event simulator → broker → schema validation → consumer → deduplication/state transition → event-time aggregation → output store/API → metrics and DLQ.

Use consumer groups and an explicit offset/acknowledgement strategy. Persist processed event IDs before acknowledging success. Duplicate delivery must not apply a business transition twice. Use a documented state machine for out-of-order events; do not overwrite newer state with older events. Define event-time watermarks and allowed lateness. Permanently invalid events go to DLQ with original payload, headers, failure stage and reason. Provide controlled replay without duplicate side effects.

## Outputs and business semantics

Produce current order lifecycle state, payment outcome counts/amounts by event-time window, shipment dispatch-to-delivery duration, duplicate/late/invalid counters, consumer lag and processing delay.

Event arrival is not business occurrence. Payment authorization is not settlement. A cancellation after dispatch must preserve shipment history and create an exception state rather than erase history.

## Recommended repository structure

- contracts/events, contracts/schemas and compatibility rules
- config/topics, consumer settings and windows
- src/producers/: deterministic event simulator
- src/consumers/: consumer groups and offset policy
- src/validation/: envelope and payload validation
- src/processing/: deduplication, state machine and event-time windows
- src/storage/: processed IDs and aggregates
- src/replay/: safe DLQ replay
- src/monitoring/: lag and latency metrics
- infra/: local broker configuration
- tests/unit, tests/integration and tests/fixtures
- reports/: benchmark and replay evidence
- docs/: architecture, runbook, decisions and incident playbook

Suggested functions: build_event, validate_event, publish_event, deduplicate_event, apply_order_transition, assign_event_window, route_to_dlq and replay_dlq_batch.

## Reliability and observability

Use bounded retries with backoff for transient errors; classify permanent validation errors separately. Define graceful shutdown, offset commit policy, consumer restart behavior and poison-message handling. Keep credentials in environment variables. Log event_id, aggregate_id, topic, partition, offset, correlation_id and processing outcome without sensitive payload fields.

Measure throughput, p50/p95 processing delay, consumer lag, duplicate rate, late-event rate and DLQ volume under a documented synthetic workload. Report machine/configuration/dataset details; do not claim production throughput from a laptop benchmark.

## Acceptance criteria

1. Valid events are consumed and reflected in outputs within a stated local target.
2. Re-delivering an event_id does not double-apply a transition or aggregate.
3. Out-of-order events follow the state machine and retain event history.
4. Events within allowed lateness update the correct window; older events follow documented policy.
5. Invalid events reach DLQ with diagnostic metadata.
6. Consumer restart and replay recover without data loss or duplicate effects.
7. Schema tests cover compatible additions and rejected breaking changes.
8. Tests cover broker interruption, duplicate delivery, invalid payload, poison event, late event and replay.

## Required evidence and change request

Submit schemas, topic/partition design, state-transition diagram, local startup instructions, test output, DLQ sample, replay report, latency/throughput measurements and incident runbook.

**Change request:** Add REFUND_ISSUED, which may arrive before the original authorization due to upstream replay. Add versioned contract/state handling, explain ordering/reconciliation and add regression tests.

## Interview topics

Explain at-least-once delivery, idempotent consumers, partition keys, offset commits, event time vs processing time, watermarks, DLQ, replay safety, consumer lag and the limits of exactly-once claims.

## Resume integrity

This is an independent simulated portfolio assignment. Report measured local results and personally implemented components; do not represent a local broker demo as a live production system.

## Implementation blueprint — streaming semantics and recovery proof

Create a deterministic producer for valid, duplicate, delayed, out-of-order and malformed events. Define versioned event schemas, topics, partition keys, retention and consumer groups. Validate before applying domain transitions; persist processed event IDs and state changes with a documented offset-commit boundary. Maintain append-only lifecycle history and a current-state projection. Route permanent failures to a DLQ and provide audited dry-run/replay controls. Expose lag, processing delay, duplicate rate, late-event count and DLQ volume.

Define typed EventEnvelope, event-specific payloads, OrderState, ConsumerOutcome and ReplayRequest. Implement parse_and_validate_event, claim_event_id, apply_event_transition, commit_processing_result, send_to_dlq, replay_dlq and calculate_stream_health.

Inject consumer termination before processing, after persistence and before offset acknowledgement; duplicate delivery; out-of-order shipment/payment; late cancellation; unsupported schema; broker interruption; and repeated DLQ replay. Demonstrate no duplicate business side effects.

Evidence: topic/partition rationale, event-state diagram, sample stream, acknowledgement strategy, DLQ/replay report, integration tests and measured local throughput/lag with hardware/workload details.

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