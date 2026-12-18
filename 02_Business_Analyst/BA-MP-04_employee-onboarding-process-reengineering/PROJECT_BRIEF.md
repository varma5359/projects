# BA-MP-04 — Employee Onboarding Process Reengineering
## Client Assignment Document | Beginner–Intermediate

**Fictional client:** NorthBridge Services Group  
**Department:** HR, IT Service Desk and People Operations  
**Your role:** Junior Business Analyst  
**Core stack:** Stakeholder analysis, Excel, SQL, BPMN, BRD/FRD, RACI, user stories, acceptance criteria and UAT.  
**Additional skill:** Jira + Confluence for cross-functional action tracking and process knowledge.  
**Guided learning:** 10–14 hours. **Data:** Synthetic employee workflow records only.

## 1. Client situation and request

After a candidate accepts an offer, HR collects joining information, the manager requests equipment and access, IT creates accounts, Facilities prepares the workplace and the employee attends orientation. Each team uses its own checklist. HR follows up manually to discover whether equipment, access or training is ready.

The Head of People Operations asks:

> "Show us the current journey from accepted offer to the employee's first 30 days. Identify missed handoffs and repeated follow-ups. Design a better process and specify what information, status updates and reminders a shared workflow should provide."

This is operational process analysis, not candidate selection or employee performance scoring.

## 2. Business objectives and questions

- Define onboarding lifecycle and start/end points.
- Clarify responsibilities among HR, manager, IT, Facilities and employee.
- Identify delayed or incomplete tasks.
- Define a consistent readiness checklist.
- Specify a shared view of progress, blockers and ownership.
- Define a 30-day follow-up process.

Questions:
1. How many onboarding cases are planned and started?
2. Which tasks are incomplete by joining date?
3. How long do key handoffs take?
4. Which teams own overdue tasks?
5. What causes tasks to be blocked?
6. Which tasks are Day-1 critical and which can follow later?

## 3. Stakeholders and discovery

| Stakeholder | Discovery focus |
|---|---|
| Head of People Operations | Success measures and process ownership |
| HR Coordinator | Required forms, checks and case creation |
| Hiring Manager | Role-specific tasks and readiness |
| IT Service Desk | Device/account setup dependencies |
| Facilities | Location-specific preparation |
| New Employee | Useful information and status communication |
| Privacy Officer | Restricted employee information and retention |

Create a RACI matrix. Define Responsible, Accountable, Consulted and Informed for each activity. Confirm accountability with process owners.

## 4. Scope and exclusions

**In scope:** accepted-offer handoff, pre-joining checklist, document completion status, equipment/access requests, Day-1 readiness, orientation, first-week tasks and 30-day follow-up.

**Out of scope:** candidate selection, payroll, background-check decisions, employee performance scoring, real HRIS integration and legal interpretation.

## 5. Data requirements

Use synthetic records and pseudonymous employee references.

- **onboarding_cases:** one row per new-hire case; onboarding_id, employee_ref, department, job_family, location_group, offer_accepted_at, planned_start_date, actual_start_date, case_status.
- **onboarding_tasks:** one row per task per case; task_id, onboarding_id, task_name, owner_team, due_date, completed_at, task_status, blocker_code, is_day_one_critical.
- **onboarding_events:** one row per status event; event_id, onboarding_id, task_id, event_type, event_at, actor_role.

Do not collect home address, personal phone, bank details, government IDs, medical details or other unnecessary sensitive information. Document primary keys, relationships and null rules.

## 6. Business rules and KPIs

- **Onboarding case count:** distinct onboarding_id created in the reporting period.
- **Task completion rate:** completed eligible tasks divided by eligible tasks due in the selected period.
- **Day-1 readiness:** cases with all required Day-1 critical tasks complete by the agreed cutoff divided by cases starting in the period.
- **Overdue task count:** open tasks with due_date earlier than report as-of date.
- **Task cycle time:** completed_at minus the documented task-start/assignment timestamp.
- **30-day follow-up completion:** eligible cases with completed follow-up divided by cases reaching the 30-day checkpoint.

Define cancelled/postponed cases. A task that is not applicable must carry an approved reason, not be silently removed from the denominator.

## 7. Functional requirements

- FR-01: Create an onboarding case after offer acceptance.
- FR-02: Record planned start date, department, location group and job family.
- FR-03: Generate an approved checklist based on role/location rules.
- FR-04: Assign one accountable owner and due date per task.
- FR-05: Support Not Started, In Progress, Blocked, Completed and Not Applicable.
- FR-06: Require blocker reason and next action for blocked tasks.
- FR-07: Provide a Day-1 readiness view for authorized users.
- FR-08: Define reminders for approaching and overdue tasks.
- FR-09: Record completion timestamp and actor role.
- FR-10: Schedule and track the 30-day check-in.

Non-functional: role-based access, minimum necessary personal data, audit history, consistent date rules and accessible status labels.

## 8. AS-IS and TO-BE analysis

Map current process across Employee, HR, Manager, IT, Facilities and People Operations. Show dependencies and parallel work. Identify waiting points and activities with no named owner.

TO-BE must:
- create a case after the accepted-offer event;
- generate an approved checklist;
- assign owners and due dates;
- expose blockers and overdue tasks;
- define a Day-1 readiness gate;
- continue post-start tasks and 30-day follow-up.

The client must classify tasks as Day-1 critical, post-start or not applicable. Do not assume all tasks must be complete before Day 1.

## 9. Required client artefacts

1. Client brief and stakeholder register.
2. Discovery questions and workshop notes.
3. AS-IS and TO-BE BPMN models.
4. RACI matrix and task ownership catalogue.
5. Onboarding checklist and dependency map.
6. Data dictionary and synthetic-data analysis.
7. KPI definitions and Excel/SQL baseline.
8. BRD and functional requirements.
9. User stories, acceptance criteria and RTM.
10. Risk/privacy register.
11. UAT plan for role access, blockers and date changes.
12. Management recommendation and handover.

## 10. Example user story

**As an HR Coordinator,** I want to see Day-1 critical tasks that remain incomplete so I can coordinate readiness before the employee joins.

Acceptance criteria:
- Given a new case is created, when role and location are selected, then the approved applicable checklist is displayed.
- Given a task is blocked, when its owner updates it, then blocker reason and next action are required.
- Given a task is Not Applicable, then an approved reason is required before it is excluded from the completion denominator.
- Given the planned start date changes, then the change is recorded and due dates are recalculated only according to documented rules.

## 11. Jira + Confluence additional skill

Create a Jira epic for New Employee Onboarding Workflow. Create stories by lifecycle stage and tasks for checklist configuration, reminder rules, reporting and access control. Link each story to RACI owner, requirement ID and UAT case. Use Confluence for process glossary, approved checklist rules, workshop decisions and policy references.

Never place confidential employee data in Jira or Confluence. Use synthetic examples. Treat these as supporting tools until confirmed in TechPhile class notes.

## 12. Reference project structure

    BA-MP-04_Employee_Onboarding_Reengineering/
    ├── README.md
    ├── project.json
    ├── client/
    │   ├── client_request.md
    │   ├── stakeholder_brief.md
    │   └── data_dictionary.md
    ├── documentation/
    │   ├── 01_discovery_notes.md
    │   ├── 02_scope_and_objectives.md
    │   ├── 03_brd.md
    │   ├── 04_functional_requirements.md
    │   ├── 05_raci_and_ownership.md
    │   ├── 06_business_rules_and_kpis.md
    │   ├── 07_requirements_traceability.md
    │   ├── 08_privacy_risk_and_assumptions.md
    │   └── 09_handover.md
    ├── process_models/
    │   ├── as_is_onboarding.bpmn
    │   ├── to_be_onboarding.bpmn
    │   └── task_dependency_map.md
    ├── analysis/
    │   ├── sql/
    │   ├── excel/
    │   └── findings.md
    ├── backlog/
    │   ├── user_stories.md
    │   └── jira_mapping.csv
    ├── uat/
    │   ├── uat_plan.md
    │   └── scenarios.csv
    ├── reports/
    │   └── onboarding_process_recommendations.md
    └── mentor/
        ├── learning_path.json
        ├── module_map.json
        └── mentor_instructions.md

Explain each file's purpose in README. Do not create empty folders.

## 13. Delivery workflow

1. Understand the request and define onboarding lifecycle.
2. Identify stakeholders and collect process facts.
3. Create RACI and current checklist.
4. Define case/task/event grain and inspect synthetic records.
5. Map AS-IS process and dependencies.
6. Calculate completion, overdue and Day-1 readiness KPIs.
7. Separate process gaps from data gaps.
8. Design TO-BE process and readiness gate.
9. Write BRD/FRD, business rules and RTM.
10. Create user stories and UAT scenarios.
11. Review privacy, access and date-change cases.
12. Prepare management handover.

## 14. Validation and edge cases

Consider postponed start dates, cancelled joinings, rehires, role/location-specific tasks, duplicate tasks, multiple dependencies, late completion, missing owners, blocked tasks and Not Applicable status. Validate KPI denominators and approved exclusions.

## 15. AI Mentor module plan

| Module | Mentor teaching focus | Artefacts |
|---|---|---|
| 1. Understand onboarding | Lifecycle, goals and stakeholders | Client brief |
| 2. Discovery and RACI | Interviewing, ownership and accountability | Discovery, RACI |
| 3. Process modelling | Parallel tasks, gateways and dependencies | AS-IS BPMN |
| 4. Data and KPIs | Case/task/event grain and operational metrics | Data dictionary, SQL/Excel |
| 5. Process redesign | Checklist, readiness gate and TO-BE | TO-BE BPMN |
| 6. Requirements | BRD, FRD, rules and traceability | Requirements |
| 7. Agile tools | Jira stories and Confluence decisions | Backlog |
| 8. UAT and handover | Role tests, edge cases and recommendations | UAT, report |

Mentor explains terms in plain English, connects artefacts to the client problem and refers to actual files. It must not invent HR policy or employee data.

## 16. Learner outcome

Explain how onboarding crosses departments, how RACI clarifies ownership, how process data reveals delays and how a future-state workflow and testable requirements improve coordination.

**Portfolio wording:** "Designed a simulated employee onboarding process improvement case with BPMN workflows, RACI, task/KPI analysis, BRD/FRD, Jira-style backlog and UAT scenarios."

Fictional case only. No real employee personal information or live HR implementation.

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
