# ADR-001 — Human approval and local payable drafts

- **Status:** Accepted
- **Date:** 2026-12-19

## Context

Invoice extraction and reconciliation can produce incomplete or conflicting evidence. A model must not authorize a financial transaction or communicate with a supplier.

## Decision

Every invoice enters a LangGraph reviewer interrupt, including clean matches. Only a reviewer/admin role may resume the checkpoint. An approve decision creates an idempotent payable draft in the local SQLite database. A reject decision marks the case rejected. No payment, ERP posting or supplier communication integration is included.

MCP exposes read-only procurement lookups and deterministic reconciliation, plus a workflow-only exception-case creation tool. Payable draft creation remains an internal service invoked after reviewer resume, not a model-callable tool.

## Consequences

- A human decision is always visible and auditable.
- Stable idempotency keys and database constraints prevent duplicate draft rows.
- The demo is reproducible without real ERP credentials.
- Production requires trusted identity, durable LangGraph checkpoints, database hardening and integration-specific authorization before any external write capability is considered.
