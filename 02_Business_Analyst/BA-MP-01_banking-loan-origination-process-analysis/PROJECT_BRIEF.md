# BA-MP-01 — Banking Loan Origination Process Analysis
## Client Assignment Document | Beginner–Intermediate

**Fictional client:** Meridian Community Bank  
**Department:** Retail Lending Operations  
**Your role:** Junior Business Analyst  
**Core stack:** Business analysis, stakeholder discovery, Excel, SQL, BPMN 2.0, BRD/FRD, user stories, acceptance criteria and UAT.  
**Additional stack skill:** Jira + Confluence for backlog management, requirements traceability and decision records.  
**Guided learning:** 10–14 hours. **Data:** Synthetic only.

## 1. Client situation and request

Meridian accepts personal-loan applications through branches and an online form. An application may pass through intake, document verification, operations review, risk review and final decision. Teams use separate spreadsheets and email. Customers call repeatedly because staff cannot consistently explain where an application is waiting.

The Head of Retail Lending asks you:

> "Show us how an application moves from initial submission to a final decision. Identify where work waits, where applications are returned for missing information, who owns each step and what a better process should look like. Document the business and system requirements so our technology team can estimate the change."

You are analysing and improving a business process. You are not building a credit-scoring or automated lending-decision model.

## 2. Business outcomes and questions

The bank wants one agreed lifecycle, clear process ownership, fewer avoidable handoffs, consistent application statuses and measurable turnaround reporting.

Answer using the supplied synthetic event data:
1. How many applications enter each stage?
2. How long does each application wait in each stage?
3. What is elapsed time from submission to decision?
4. How often are applications returned for missing or invalid documents?
5. Which stage has the largest queue or rework volume?
6. Which cases are pending, and which team owns the next action?

Do not infer employee performance or root cause from elapsed time alone.

## 3. Stakeholders and discovery

| Stakeholder | Information to obtain |
|---|---|
| Head of Lending | Service objectives, process boundaries and success measures |
| Branch Relationship Manager | Intake steps, required information and handoff |
| Loan Operations Officer | Document checklist, completeness rules and rework reasons |
| Risk Reviewer | Review handoff and permitted status outcomes |
| Customer Service Lead | Customer-visible statuses and communication |
| Compliance Representative | Audit, access and retention controls |
| Technology Product Owner | User roles, system events and integration constraints |

Record each discovery question, answer, source, owner and confirmation status. Mark missing answers as To Confirm; do not invent bank policy.

## 4. Scope and exclusions

**In scope:** application intake, document completeness, operations review, risk-review handoff, decision recording, customer status communication, exception handling and process reporting.

**Out of scope:** credit scoring, lending policy design, automated approval recommendations, payment disbursement, real bank integration and production deployment.

## 5. Data requirements

Use one row per application event in the event table. Do not treat each event as a separate application.

| Field | Meaning and rule |
|---|---|
| application_id | Stable application identifier |
| event_id | Unique event record |
| customer_ref | Synthetic, non-identifying reference |
| channel | Branch or Online |
| submitted_at | Application submission timestamp |
| event_name | Submitted, Documents Requested, Documents Received, Operations Review, Risk Review or Decision Recorded |
| event_at | Timestamp of the event; cannot precede submission |
| owner_team | Team responsible for the event |
| status | Agreed process status |
| exception_code | Reason for a hold or rework |
| decision_at | Final decision timestamp, blank until decided |

Create a data dictionary with definition, type, example, allowed values, null policy and source. If application attributes and events are supplied separately, preserve their separate grains.

## 6. Business rules and KPI definitions

- **Applications received:** distinct application_id with a Submitted event in the reporting period.
- **Decision turnaround:** decision timestamp minus submission timestamp for decided applications.
- **Stage waiting time:** next relevant event timestamp minus stage-entry timestamp. Explain incomplete intervals.
- **Rework rate:** applications with at least one qualifying rework event divided by applications entering the measured process.
- **Document return rate:** applications with a qualifying Documents Requested event divided by applications submitted.
- **Open application:** submitted application with no final decision event as of the extract timestamp.

State reporting period, time unit and timezone. Do not average incomplete stage intervals. Use median or percentile measures where useful and explain the population.

## 7. Business requirements

### Functional requirements
- FR-01: Model the process from submission to final decision, including exception loops.
- FR-02: Identify the responsible role/team for every activity.
- FR-03: Define a document-completeness checkpoint before downstream review.
- FR-04: Define internal and customer-visible application statuses.
- FR-05: Specify each status transition, trigger, owner and permitted next state.
- FR-06: Capture reason codes for returned or paused applications.
- FR-07: Allow staff to identify applications awaiting action by team and age.
- FR-08: Record an auditable history of important status changes.

### Non-functional and control requirements
Role-based access, minimum necessary customer data, auditable status changes, consistent timezone, clear distinction between pending and completed cases, and reporting definitions that can be reproduced.

## 8. Required analysis and artefacts

1. Stakeholder register and discovery log.
2. AS-IS BPMN 2.0 model with pools/lanes, events, tasks, gateways and exception paths.
3. Process glossary and status-transition table.
4. Issue catalogue separating evidence, hypothesis and unresolved question.
5. SQL/Excel process baseline and KPI dictionary.
6. TO-BE BPMN model with proposed changes identified.
7. BRD describing objectives, scope, rules and requirements.
8. FRD describing roles, fields, statuses and transitions.
9. User stories with acceptance criteria.
10. Requirements Traceability Matrix (RTM).
11. UAT plan with normal, negative and exception scenarios.
12. Decision log, assumptions, risks and client handover.

## 9. Example user story

**As a Loan Operations Officer,** I want to see applications waiting for document verification so I can work on the oldest eligible cases first.

Acceptance criteria:
- Given an application is submitted with incomplete required documents, when intake validation finishes, then its status becomes Documents Required.
- Given all required documents are received and pass the documented check, when the check is completed, then the case can move to Operations Review.
- Given a document is rejected, when the officer records the rejection, then a reason code and timestamp are required.
- Given a final decision is recorded, the case cannot return to an active earlier state without an authorized correction event.

## 10. Additional skill: Jira + Confluence

Create a Jira epic for the loan-origination improvement. Add stories for intake, document verification, review handoffs, status visibility and audit history. Link every story to a requirement ID and UAT case. Use Confluence for workshop notes, glossary, approved requirements and decision records.

Traceability must remain explicit: Requirement ID → Jira issue → BPMN activity or screen → UAT case. A ticket is not a replacement for a complete requirement. Jira/Confluence are Supporting or Optional until confirmed in the matching TechPhile day-wise class notes.

## 11. Reference project folder structure

    BA-MP-01_Banking_Loan_Origination/
    ├── README.md
    ├── project.json
    ├── client/
    │   ├── client_context.md
    │   ├── discovery_brief.md
    │   └── synthetic_data_dictionary.md
    ├── documentation/
    │   ├── 01_stakeholder_register.md
    │   ├── 02_discovery_workshop_notes.md
    │   ├── 03_business_requirements_brd.md
    │   ├── 04_functional_specification_frd.md
    │   ├── 05_business_rules_and_status_model.md
    │   ├── 06_kpi_dictionary.md
    │   ├── 07_requirements_traceability_matrix.md
    │   ├── 08_risk_assumptions_decisions.md
    │   └── 09_client_handover.md
    ├── process_models/
    │   ├── as_is_process.bpmn
    │   ├── to_be_process.bpmn
    │   └── process_glossary.md
    ├── analysis/
    │   ├── sql/
    │   ├── excel/
    │   └── findings.md
    ├── backlog/
    │   ├── epics_and_user_stories.md
    │   └── jira_traceability.csv
    ├── uat/
    │   ├── uat_plan.md
    │   └── uat_scenarios.csv
    ├── reports/
    │   └── process_baseline_and_recommendations.md
    └── mentor/
        ├── learning_path.json
        ├── module_map.json
        └── mentor_instructions.md

Explain each file's purpose in README. Include only real assets, not empty placeholder folders.

## 12. Delivery workflow

1. Read the client request and identify business outcomes.
2. Build the stakeholder register and discovery questions.
3. Define process start/end, actors, events and exceptions.
4. Profile event data; validate IDs and timestamp ordering.
5. Create AS-IS BPMN and process glossary.
6. Calculate baseline KPIs using SQL/Excel.
7. Identify bottlenecks and separate evidence from hypotheses.
8. Design TO-BE process and compare it with AS-IS.
9. Write BRD, FRD, business rules and RTM.
10. Create user stories and acceptance criteria.
11. Prepare UAT, including negative and exception paths.
12. Record risks, assumptions, open questions and handover recommendations.

## 13. Validation and edge cases

Check duplicate event IDs, events before submission, missing timestamps, multiple decision events, applications with no decision, out-of-order events, reopened applications and inconsistent team names. Verify that each requirement maps to a process element or UAT case.

## 14. AI Mentor module-by-module teaching plan

| Module | Mentor teaches | Project artefacts |
|---|---|---|
| 1. Client context | Lending lifecycle, problem and stakeholders | Client brief |
| 2. Discovery | Interview questions, assumptions and workshops | Discovery notes |
| 3. Process modelling | BPMN events, tasks, gateways, lanes and loops | AS-IS BPMN |
| 4. Process analysis | Event grain, timestamps, turnaround and rework | Data dictionary, SQL, Excel |
| 5. Process redesign | Root causes, TO-BE workflow and controls | Findings, TO-BE BPMN |
| 6. Requirements | BRD vs FRD, rules and traceability | BRD, FRD, RTM |
| 7. Agile tools | Stories, acceptance criteria, Jira and Confluence | Backlog |
| 8. UAT and handover | Test scenarios, risks and stakeholder communication | UAT, handover |

For each module, explain what the concept is, why the bank needs it, how the analyst applies it, what the artefact should contain and how it connects to the next module. Refer to actual files; never invent analysis results.

## 15. Learner outcome

Explain how a loan application process is discovered, mapped, measured and redesigned; how business rules become traceable requirements; and how stories and UAT help a delivery team implement the agreed process.

**Portfolio wording:** "Created a simulated business analysis case for a retail-loan origination workflow, including AS-IS/TO-BE BPMN, process KPI analysis, BRD/FRD, requirements traceability, Jira-style backlog and UAT scenarios."

This is a fictional learning scenario, not a real bank engagement, production process or credit-risk assessment.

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
