# BA-MP-02 — E-Commerce Returns, Refunds and Disputes Transformation
## Client Assignment Document | Beginner–Intermediate

**Fictional client:** ShopSphere Online Marketplace  
**Department:** Customer Experience, Payments and Fulfilment  
**Your role:** Junior Business Analyst  
**Core stack:** Stakeholder discovery, Excel, SQL, BPMN, BRD/FRD, user stories, acceptance criteria and UAT.  
**Additional skill:** Jira + Confluence for cross-team backlog and decision traceability.  
**Guided learning:** 10–14 hours. **Data:** Synthetic only.

## 1. Client situation and request

ShopSphere sells consumer products through a website and mobile app. A return may require authorization, parcel receipt, warehouse inspection, refund approval and payment-provider confirmation. Customer Support, Warehouse and Finance maintain separate notes. Customers receive conflicting updates, while Finance cannot distinguish an approved refund from one successfully processed.

The Head of Customer Experience asks:

> "Map what happens from the moment a customer asks to return an item until the refund is completed or the case is closed. Explain exception paths, define who owns each action and write requirements for one reliable case status."

This is a business process and requirements assignment. Do not build a payment gateway or interpret consumer law.

## 2. Business objectives

- Make the return/refund lifecycle understandable across teams.
- Separate return authorization, physical receipt, inspection, refund approval and payment processing.
- Reduce avoidable transfers and repeated customer contacts.
- Define ownership and service measurement points.
- Specify a consistent, auditable case workflow.

Questions to answer:
1. How many return cases are created?
2. How long from request to authorization?
3. How long from warehouse receipt to inspection outcome?
4. How long from refund approval to provider confirmation?
5. What exception reasons occur?
6. Which team currently owns each pending case?

## 3. Stakeholders and discovery

| Stakeholder | Discovery focus |
|---|---|
| Customer Support Lead | Case creation, required information and customer updates |
| Returns Policy Owner | Eligibility rules and approved exclusions |
| Warehouse Supervisor | Parcel receipt and inspection outcomes |
| Finance Operations | Refund authorization and controls |
| Payment Operations | Pending, failed, succeeded and reversed provider states |
| Product Owner | Case-management capabilities and user roles |

Record answer, source, owner and confirmation status. If a policy value is absent, raise a question rather than inventing it.

## 4. Scope

**In scope:** return request, eligibility, authorization, shipping/receipt, inspection, refund approval, payment status, notifications, disputes and escalation.

**Out of scope:** actual payment processing, card data, legal policy interpretation, fraud scoring, warehouse hardware and production deployment.

## 5. Data contract and grain

Use synthetic records. Keep case-level, order-line-level and event-level records separate.

| Field | Meaning |
|---|---|
| case_id | Unique return case |
| order_id | Original order reference |
| order_line_id | Specific returned item line |
| customer_ref | Synthetic customer key |
| request_at | Return request timestamp |
| reason_code | Customer-stated reason |
| eligibility_status | Eligible / Ineligible / Review |
| authorization_at | Authorization timestamp |
| warehouse_received_at | Physical receipt timestamp |
| inspection_result | Resellable / Damaged / Missing / Not Inspected |
| refund_approved_at | Approval timestamp |
| refund_amount | Approved amount and documented currency |
| payment_status | Not Started / Pending / Succeeded / Failed / Reversed |
| closed_at | Case closure timestamp |
| owner_team | Current responsible team |

If the source is event-based, define event_id, case_id, event_type, event_at, actor_team and reason_code. Create a data dictionary and mapping to the actual source fields.

## 6. Business rules and KPIs

Policy-dependent rules must be marked Client Confirmation Required.

- **Return request volume:** distinct case_id created during the period.
- **Authorization turnaround:** authorization_at minus request_at for authorized cases.
- **Warehouse processing time:** inspection outcome time minus warehouse receipt time.
- **Refund processing time:** provider outcome time minus refund approval time.
- **Refund completion rate:** cases with Succeeded payment status divided by approved refund cases in the same cohort and observation window.
- **Exception rate:** cases with one or more defined exception events divided by return cases.
- **Open case:** case not in a documented terminal status as of extract time.

Approval is not payment completion. Separate approved amount from successfully processed amount. Explicitly handle partial refunds and multi-line orders.

## 7. Requirements

Functional:
- FR-01: Create a return case linked to an order and order line.
- FR-02: Capture request time, reason and policy-required information.
- FR-03: Record eligibility outcome and reason.
- FR-04: Track authorization, shipment, receipt and inspection separately.
- FR-05: Record inspection outcome and assign exceptions to an owner.
- FR-06: Separate refund approval from provider processing.
- FR-07: Record pending, failed, succeeded and reversed payment states.
- FR-08: Show current owner, next action and age of open cases.
- FR-09: Preserve status-change history.
- FR-10: Provide customer-facing wording without exposing internal notes.

Non-functional: role-based access, no card security data, consistent currency/timezone, searchable audit history, and duplicate-event protection.

## 8. Process analysis

Create an AS-IS BPMN model with Customer, Support, Warehouse, Finance and Payment Provider lanes. Include ineligible requests, missing parcels, damaged items, failed refunds and disputes.

Create an exception catalogue with exception ID, trigger, owner, customer impact, business risk, workaround, proposed requirement and evidence source.

The TO-BE model must make ownership explicit and separate operational case status from payment status.

## 9. Required client artefacts

1. Stakeholder register and discovery notes.
2. AS-IS and TO-BE BPMN diagrams.
3. Returns/refunds glossary and status lifecycle.
4. Policy questions and assumptions register.
5. Exception catalogue and root-cause hypotheses.
6. SQL/Excel baseline analysis and KPI dictionary.
7. BRD and functional requirements.
8. User stories, acceptance criteria and RTM.
9. UAT plan with normal, negative and exception scenarios.
10. Privacy/control assessment, decision log and client handover.

## 10. Example user story

**As a Finance Operations Analyst,** I want to see refunds approved but not confirmed by the payment provider so I can investigate pending or failed transactions.

Acceptance criteria:
- Given a refund is approved but provider confirmation is pending, then the case displays Refund Pending, not Refund Completed.
- Given a provider failure event is received, then the reason and audit history are recorded.
- Given the same provider event arrives twice, it must not create a second refund record.
- Given one item from a multi-item order is returned, the refund must map to the correct order line.

## 11. Jira + Confluence skill

Create a Jira epic called Returns and Refunds Case Visibility. Organize stories by request, eligibility, authorization, warehouse, inspection, refund and closure. Link each story to a requirement ID and UAT case. Use Confluence for policy discovery notes, glossary, exception decisions and approved process documentation.

A Jira ticket is not a full requirement. Document the mapping between workflow status and business case status. Jira/Confluence are supporting tools until confirmed in TechPhile day-wise notes.

## 12. Reference project structure

    BA-MP-02_Returns_Refunds_Transformation/
    ├── README.md
    ├── project.json
    ├── client/
    │   ├── client_request.md
    │   ├── policy_questions.md
    │   └── synthetic_data_dictionary.md
    ├── documentation/
    │   ├── 01_stakeholders_and_discovery.md
    │   ├── 02_scope_and_objectives.md
    │   ├── 03_brd.md
    │   ├── 04_functional_requirements.md
    │   ├── 05_status_and_business_rules.md
    │   ├── 06_exception_catalogue.md
    │   ├── 07_kpi_dictionary.md
    │   ├── 08_requirements_traceability.md
    │   ├── 09_risk_privacy_and_controls.md
    │   └── 10_client_handover.md
    ├── process_models/
    │   ├── as_is_returns_process.bpmn
    │   ├── to_be_returns_process.bpmn
    │   └── status_lifecycle.md
    ├── analysis/
    │   ├── sql/
    │   ├── excel/
    │   └── findings.md
    ├── backlog/
    │   ├── user_stories.md
    │   └── jira_requirement_mapping.csv
    ├── uat/
    │   ├── uat_plan.md
    │   └── scenarios.csv
    ├── reports/
    │   └── client_recommendations.md
    └── mentor/
        ├── learning_path.json
        ├── module_map.json
        └── mentor_instructions.md

Explain each file in README and include only actual assets.

## 13. Delivery workflow

1. Define lifecycle boundaries and business outcomes.
2. Interview stakeholders and separate policy from assumptions.
3. Define case, order-line and event grains.
4. Profile synthetic data and validate timestamps/statuses.
5. Draw AS-IS BPMN and identify handoffs.
6. Analyse volumes, durations, pending cases and exception reasons.
7. Build exception catalogue and TO-BE process.
8. Write BRD, functional requirements and status transitions.
9. Convert requirements into stories and acceptance criteria.
10. Link stories to UAT and traceability IDs.
11. Review privacy, audit, duplicate events and provider failures.
12. Present recommendations and unresolved policy decisions.

## 14. Validation and edge cases

Check duplicate case/event IDs, unknown statuses, missing order-line references, out-of-order timestamps, refunds exceeding eligible amounts, partial returns, multiple refunds, provider retries and cases still pending at extract time. Do not silently change source records.

## 15. AI Mentor modules

| Module | Mentor teaching focus | Artefacts |
|---|---|---|
| 1. Client lifecycle | Returns, refunds, disputes and teams | Client request, glossary |
| 2. Discovery | Policy questions and stakeholder needs | Discovery notes |
| 3. Data understanding | Case vs order line vs event | Data dictionary |
| 4. Process mapping | BPMN, handoffs and exceptions | AS-IS model |
| 5. Business analysis | KPIs, SQL/Excel and bottlenecks | Analysis |
| 6. Process redesign | TO-BE lifecycle and ownership | TO-BE model |
| 7. Requirements | BRD, FRD, rules and RTM | Requirements |
| 8. Agile tools | Stories, Jira and Confluence | Backlog |
| 9. UAT and handover | Scenarios, controls and recommendations | UAT, report |

Mentor must explain concepts in plain English, use actual project files and never invent policy or results.

## 16. Learner outcome

Explain how a multi-team returns process works, why refund approval differs from payment completion, how exceptions are analysed and how process models, requirements, backlog items and UAT support a reliable system change.

**Portfolio wording:** "Produced a simulated e-commerce returns and refunds analysis package covering AS-IS/TO-BE BPMN, exception analysis, lifecycle requirements, user stories, traceability and UAT."

Fictional scenario only. No payment processing or legal advice.

## 1. Experience-level implementation pathway (0–3 years)

### 0–1 years — build the core assignment
Work through the existing discovery and analysis tasks in sequence. Identify the stakeholders, document the current process and pain points, clarify definitions and assumptions, and produce the required business requirements, process artefacts, user stories and acceptance criteria. Keep recommendations traceable to evidence gathered in the scenario.

### 1–2 years — deliver independently and validate end to end
Maintain requirement IDs and traceability from stakeholder need to process/design artefact, functional requirement, user story, test case and UAT outcome. Facilitate structured reviews, resolve conflicting definitions, analyse exceptions and document change impacts. Validate KPI logic and process outcomes with representative examples.

### 2–3 years — strengthen governance and delivery readiness
Within the existing scope, improve decision logs, ownership, risk/control analysis, privacy, change governance, stakeholder sign-off and operational handover. Make requirements testable and measurable, surface unresolved assumptions, and document trade-offs. Do not add new business capabilities or make optional tools mandatory.

### Technology tier rule
- **Core:** analysis methods and tools explicitly identified as primary, required or mandatory in this brief.
- **Supporting:** tools already named for collaboration, diagrams, documentation, validation or delivery tracking.
- **Optional stretch:** any explicitly optional or advanced method/tool; it is not required to complete the core assignment.
- No additional framework or platform is introduced by this guidance. Record any unspecified implementation choice as an assumption for stakeholder confirmation.
