# BA-MP-05 — Hospital Appointment and Patient Flow Requirements
## Client Assignment Document | Intermediate

**Fictional client:** Lakeside Multi-Specialty Clinic Network  
**Department:** Patient Administration and Digital Operations  
**Your role:** Junior Business Analyst  
**Core stack:** Stakeholder analysis, Excel, SQL, BPMN, BRD/FRD, user stories, acceptance criteria, UAT and privacy-by-design.  
**Additional skill:** Jira + Confluence for requirements coordination and controlled documentation.  
**Guided learning:** 10–14 hours. **Data:** Synthetic appointment operations only.

## 1. Client situation and request

Lakeside operates several outpatient clinics. Patients book appointments by phone or a basic web form. Reception confirms appointments; patients may reschedule or cancel; staff record check-in and consultation-start events. Clinics use different status labels. Managers cannot consistently distinguish a no-show from a prior cancellation or an operational delay.

The Operations Director asks:

> "Help us understand the journey from appointment request to check-in and visit completion. Clarify appointment outcomes, show where scheduling and waiting issues occur, and document what a shared appointment system must do for reception teams and clinic managers."

This is administrative workflow analysis. Do not provide medical advice, triage rules or clinical recommendations.

## 2. Business objectives and questions

- Standardize appointment statuses across clinics.
- Clarify booking, confirmation, rescheduling and cancellation.
- Separate arrival, check-in, waiting and consultation events.
- Understand appointment utilization and administrative delays.
- Define requirements for a consistent patient administration workflow.
- Protect privacy in reports and process documentation.

Questions:
1. How many appointments are requested, booked, confirmed and completed?
2. What proportion are cancelled or marked no-show?
3. What is the time difference between scheduled start and check-in?
4. How long between check-in and consultation start?
5. Which clinic or appointment type has high reschedule activity?
6. Which exceptions require staff follow-up?

## 3. Stakeholders and discovery

| Stakeholder | Discovery focus |
|---|---|
| Operations Director | Service measures and process boundaries |
| Clinic Manager | Local process variations |
| Reception Team Lead | Booking, changes and check-in |
| Scheduling Coordinator | Capacity, slot availability and conflicts |
| Patient Experience Lead | Approved confirmations and reminders |
| Privacy Officer | Data permitted in operational reports |
| Technology Product Owner | Roles, status transitions and system constraints |

Record clinic-specific differences. Do not force a common rule without process-owner approval.

## 4. Scope and exclusions

**In scope:** appointment request, slot selection, booking confirmation, rescheduling, cancellation, arrival, check-in, waiting, consultation start/end status, no-show handling and administrative reporting.

**Out of scope:** clinical triage, diagnosis, treatment recommendations, medical-record content, insurance adjudication, real patient integration and production deployment.

## 5. Data requirements and grain

Use synthetic, pseudonymous data only.

- **appointments:** one row per appointment booking instance; appointment_id, patient_ref, clinic_id, specialty_group, appointment_type, created_at, scheduled_start_at, scheduled_end_at, appointment_status, booking_channel.
- **appointment_events:** one row per lifecycle event; event_id, appointment_id, event_type, event_at, actor_role, reason_code.
- **clinic_slots:** one row per offered slot; slot_id, clinic_id, specialty_group, slot_start_at, slot_end_at, slot_status.

Do not store names, addresses, phone numbers, government IDs, diagnoses or clinical notes. A patient_ref must be synthetic and non-identifying.

## 6. Business definitions and KPIs

Agree exact definitions with the process owner:
- **Appointments booked:** distinct appointment_id created in the period.
- **Cancellation rate:** qualifying cancellations divided by eligible appointments; define late cancellations separately if needed.
- **No-show rate:** appointments marked No Show divided by appointments expected to attend, excluding documented cancellations/reschedules according to agreed rules.
- **Reschedule rate:** appointment instances with a reschedule event divided by the agreed eligible population.
- **Check-in variance:** check-in timestamp minus scheduled start timestamp; negative means early arrival.
- **Waiting time:** consultation start minus check-in, where both exist.
- **Slot utilization:** occupied eligible slots divided by available eligible slots for the defined clinic/time period. Define blocked slots and provider unavailability.

Do not label long waits as clinical delays. The assignment measures administrative timestamps only.

## 7. Functional requirements

- FR-01: Create an appointment request with clinic, specialty group, appointment type and preferred time.
- FR-02: Display available slots under agreed scheduling rules.
- FR-03: Prevent confirmation of a slot already assigned to another active appointment.
- FR-04: Record booking confirmation and communication status.
- FR-05: Support reschedule and cancellation with reason codes.
- FR-06: Record arrival and check-in separately from booking status.
- FR-07: Allow authorized staff to record consultation-start and visit-completion events.
- FR-08: Distinguish No Show from Cancelled and Rescheduled.
- FR-09: Provide operational views by clinic, date, specialty group and status.
- FR-10: Maintain audit history for appointment changes.

Non-functional: role-based access, minimum necessary patient data, privacy-safe reporting, consistent timezone, accessible terminology and auditable changes.

## 8. Process modelling and analysis

Create AS-IS BPMN lanes for Patient, Reception, Scheduling, Clinic Operations and Appointment System. Include unavailable slots, reschedule, cancellation, early/late arrival, no-show and clinic-initiated changes.

Create a status catalogue separating:
- booking lifecycle: Requested, Booked, Confirmed, Cancelled, Rescheduled;
- attendance lifecycle: Not Arrived, Checked In, No Show;
- visit lifecycle: Waiting, In Progress, Completed.

The exact model must be approved by the process owner. Do not combine unrelated states into one ambiguous field.

Analyse appointment volume, status distribution, reschedules, no-shows, slot utilization and administrative waiting intervals using synthetic records. Segment only where data volume and privacy allow.

## 9. Required client artefacts

1. Client request and stakeholder register.
2. Discovery notes and clinic variation register.
3. Appointment lifecycle glossary and status catalogue.
4. AS-IS and TO-BE BPMN diagrams.
5. Data dictionary and synthetic source mapping.
6. KPI dictionary and SQL/Excel analysis.
7. BRD and functional requirements.
8. User stories, acceptance criteria and RTM.
9. Privacy and access requirements.
10. UAT for booking, slot conflict, cancellation, reschedule and attendance.
11. Operational recommendation and handover.

## 10. Example user story

**As a Reception Coordinator,** I want to distinguish a cancelled appointment from a no-show so clinic attendance reports are accurate.

Acceptance criteria:
- Given an appointment is cancelled before its scheduled time, then it is not counted as a no-show.
- Given a patient checks in, the attendance event is recorded separately from booking status.
- Given a slot is assigned to an active appointment, a second confirmation must be prevented or routed to an approved override.
- Given a clinic changes an appointment, actor, reason and timestamp are recorded under approved policy.

## 11. Jira + Confluence additional skill

Create a Jira epic for Consistent Outpatient Appointment Journey. Organize stories around booking, slot management, confirmation, rescheduling, cancellation, check-in and reporting. Link each story to requirement ID, BPMN activity and UAT case. Use Confluence for glossary, clinic variation register, discovery decisions and approved status definitions.

Never place patient-identifying or clinical information in tickets or shared notes. Treat these tools as supporting skills until confirmed in TechPhile curriculum.

## 12. Reference project structure

    BA-MP-05_Clinic_Appointment_Patient_Flow/
    ├── README.md
    ├── project.json
    ├── client/
    │   ├── client_request.md
    │   ├── clinic_stakeholder_brief.md
    │   └── synthetic_data_dictionary.md
    ├── documentation/
    │   ├── 01_discovery_and_clinic_variations.md
    │   ├── 02_scope_and_business_objectives.md
    │   ├── 03_appointment_lifecycle_glossary.md
    │   ├── 04_brd.md
    │   ├── 05_functional_requirements.md
    │   ├── 06_status_and_business_rules.md
    │   ├── 07_kpi_dictionary.md
    │   ├── 08_requirements_traceability.md
    │   ├── 09_privacy_and_access_requirements.md
    │   └── 10_handover.md
    ├── process_models/
    │   ├── as_is_appointment_flow.bpmn
    │   ├── to_be_appointment_flow.bpmn
    │   └── appointment_status_model.md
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
    │   └── clinic_operations_recommendations.md
    └── mentor/
        ├── learning_path.json
        ├── module_map.json
        └── mentor_instructions.md

Explain each file's purpose and include only real assets.

## 13. Delivery workflow

1. Understand request and define journey boundaries.
2. Identify stakeholders and clinic variations.
3. Agree appointment, event and slot data grains.
4. Build glossary and status catalogue.
5. Validate event timestamps and appointment status history.
6. Map AS-IS process and exception paths.
7. Calculate operational KPIs and document denominators.
8. Design TO-BE workflow and role permissions.
9. Write BRD/FRD, business rules and RTM.
10. Create stories and acceptance criteria.
11. Design UAT for booking conflicts and lifecycle edge cases.
12. Present findings, privacy controls and unresolved decisions.

## 14. Validation and edge cases

Check duplicate appointment/event IDs, overlapping active bookings, clinic timezone, early/late arrivals, multiple reschedules, cancellation after check-in, no-show corrections, clinic closures and missing consultation events. Explain their effect on KPI calculations.

## 15. AI Mentor module plan

| Module | Mentor teaching focus | Artefacts |
|---|---|---|
| 1. Client context | Outpatient administration and stakeholders | Client request |
| 2. Discovery | Clinic differences and policy questions | Discovery notes |
| 3. Data understanding | Appointment vs event vs slot | Data dictionary |
| 4. Process modelling | BPMN, lifecycle and exception paths | AS-IS BPMN |
| 5. Operational analysis | Cancellation, no-show, waiting and utilization | SQL/Excel |
| 6. Requirements | BRD, FRD, status rules and privacy | Requirements |
| 7. Agile delivery | Stories, Jira and Confluence | Backlog |
| 8. TO-BE and UAT | Future process, booking conflicts and scenarios | TO-BE BPMN, UAT |
| 9. Handover | Findings, limitations and stakeholder communication | Final report |

Mentor must explain administrative terms in plain language, teach from actual files and avoid clinical recommendations or invented patient data.

## 16. Learner outcome

Explain how an appointment journey is modelled, why booking and attendance statuses differ, how operational KPIs are defined and how privacy-aware requirements and UAT support a consistent clinic workflow.

**Portfolio wording:** "Created a simulated outpatient appointment process analysis with AS-IS/TO-BE BPMN, appointment lifecycle definitions, operational KPI analysis, BRD/FRD, Jira-style backlog and UAT."

Fictional administrative workflow only. No patient data, clinical advice or production integration.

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
