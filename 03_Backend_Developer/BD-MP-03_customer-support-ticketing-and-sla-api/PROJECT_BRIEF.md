# BD-MP-03 — Customer Support Ticketing and SLA Management API

## Client assignment documentation | Beginner to intermediate

**Fictional client:** Northstar Help Services (fictional)  
**Department:** Customer Support Operations  
**Your role:** Junior Python Backend Developer  
**Project type:** Business application with REST API and a simple Streamlit interface  
**Suggested guided effort:** 20–30 hours  
**Primary stack:** Python, Django, Django REST Framework, MySQL, Streamlit, Postman, Django tests/pytest  
**Documentation:** Swagger / OpenAPI where covered in the TechPhile backend classes  
**Data:** Synthetic records only. This is a simulated portfolio engagement, not a real client deployment.

---

# 1. Project overview

Northstar Help Services handles customer questions for a fictional software company. Requests arrive by email and are copied into a shared spreadsheet. Supervisors cannot reliably see ticket ownership, priority, due times or escalation history. The client wants a backend ticketing workflow with role-based access and a small Streamlit dashboard for agents and supervisors.

## 1.1 Current business situation

A support agent creates a ticket, categorises it, assigns it to a queue or agent and updates it while communicating with the customer. Supervisors monitor overdue work and reassign tickets. SLA targets depend on priority and the business calendar. For this learning project, SLA calculations use a clearly documented simplified calendar rule; public holidays and enterprise workforce integrations are out of scope unless taught.

## 1.2 Client request

> "We need every support request to have an owner, priority and clear status. Agents should know what to work on next, and supervisors should be able to identify tickets that are approaching or breaching their response target."

## 1.3 Business outcomes the application must support

- Create and manage tickets with controlled status transitions.
- Assign tickets to agents and queues with permissions.
- Calculate response and resolution targets using documented rules.
- Record internal notes and customer-visible replies separately.
- Track status, assignment and escalation history.
- Provide Streamlit views for agents and supervisors.

The application must make these workflows reliable and understandable. Do not claim that the simulated client achieved financial savings, faster operations or other business impact. Measure only the behaviour demonstrated by your own implementation and tests.

# 2. Stakeholders and discovery

| Stakeholder | Responsibility | Questions to resolve |
|---|---|---|
| Business owner | Defines business rules and priorities | Which workflow is most important? What is out of scope? |
| Operations user | Performs daily transactions | What information is required before a transaction can be saved? |
| Team supervisor | Reviews exceptions and team activity | Which actions require approval? |
| Support / administrator | Manages users and configuration | How are access and audit history controlled? |
| Technical owner | Maintains the application | What are the data, security, backup and recovery expectations? |

Before implementation, write discovery notes answering these questions:

1. Who creates each record and who is allowed to change it?
2. Which fields are mandatory, optional or conditionally required?
3. What statuses are valid, and which status transitions are prohibited?
4. What should happen when two users attempt the same operation?
5. Which actions require authentication, ownership checks or elevated permissions?
6. What should the user see when input is invalid or a record cannot be found?
7. Which business reports or operational views are needed?
8. What data should be retained in the audit history?

Record unanswered questions as assumptions. Do not silently invent client policy.

# 3. Scope and boundaries

## 3.1 Included

- A Django project with clearly separated Django apps or modules.
- Relational MySQL data model with appropriate primary keys, foreign keys, constraints and indexes.
- Django REST Framework API endpoints for the agreed workflows.
- Input validation, consistent response/error handling and permission checks.
- A small Streamlit interface that consumes the REST API.
- API testing in Postman and automated tests using the taught Django testing / pytest approach.
- Setup instructions, sample synthetic data, API documentation and operational notes.
- A module-by-module AI Mentor teaching sequence.

## 3.2 Not included

- A React, Angular, Vue or other JavaScript frontend.
- A separate HTML/CSS/JavaScript application.
- Real payment processing, real customer personal data or live third-party credentials.
- Production scale, compliance certification or uptime claims.
- Tools not covered in the TechPhile Backend Developer class notes as mandatory prerequisites.

# 4. Technology and application architecture

## 4.1 Required architecture

```text
User
  |
  v
Streamlit UI
  |  HTTP requests (JSON)
  v
Django REST Framework API
  |
  v
Django business logic / validation / permissions
  |
  v
MySQL database
```

Streamlit is the presentation layer only. It must call the Django REST API for application data and actions. Do not connect Streamlit directly to MySQL or duplicate business rules in Streamlit. The API remains the source of truth.

## 4.2 Technology rules

- **Python:** functions, modules, OOP and exception handling.
- **Django:** project configuration, apps, models, ORM, migrations and authentication.
- **Django REST Framework:** serializers, views/viewsets, routers, permissions and API responses.
- **MySQL:** relational persistence, keys, relationships and constraints.
- **Streamlit:** forms, tables, filters, navigation and API calls using Python. Keep the interface intentionally simple.
- **Postman:** request collections for success, validation failure, authentication and permission cases.
- **Django tests / pytest:** automated tests for business rules, API behaviour and important edge cases.
- **Swagger / OpenAPI:** document endpoints if this topic is included in the active class notes.

If a class cohort has not yet covered a named tool, the AI Mentor must teach the project using the taught alternative or label that tool optional. Do not make Redis, Celery, payment gateways, cloud services, CI/CD or a frontend framework mandatory.

## 4.3 Django app boundaries and responsibilities

Build this project as a modular Django codebase with **6 focused Django apps**. These are genuine business boundaries, not empty folders created to increase the app count. Each app owns its related models, serializers, API views, URLs, services, permissions and tests where those components are needed. Keep shared configuration in the Django project package.

| Django app | Responsibility and ownership |
|---|---|
| `accounts` | User profiles, authentication integration and account status. |
| `customers` | Customer organisations, contact references and customer visibility rules. |
| `teams` | Support teams, agent membership, roles, queues and assignment rules. |
| `tickets` | Ticket records, categories, priorities, status transitions and ticket history. |
| `conversations` | Public replies, internal notes, attachments metadata and message visibility. |
| `sla` | Business calendars, SLA policies, due-time calculation, breach records and escalation events. |

### App design rules
- Keep each model in the app that owns its business lifecycle; use foreign keys for relationships across apps.
- Put cross-model workflows in a clear service function in the app that owns the workflow (for example, stock reservation belongs to `inventory`, not a Streamlit page).
- Avoid circular imports and avoid making every app import every other app. Use narrow service interfaces and Django signals only when there is a justified event-style need.
- Keep authentication and authorization enforced in DRF; app separation does not replace object-level permission checks.
- Create migrations and tests for each app that has models or business rules. Do not create an app with no meaningful responsibility.
- Do not split every model into a separate app. The goal is cohesive modules with low coupling, not maximum app count.

# 5. Functional requirements

1. An authenticated requester or authorised agent can create a ticket with subject, description, category and contact reference.
2. Each ticket receives a unique human-readable reference and an initial status.
3. Agents can view tickets assigned to them or their permitted team; supervisors can view their team queue.
4. Ticket priority is selected from an agreed set and determines response/resolution target durations.
5. The API records created_at, first_response_at, resolved_at and due timestamps as appropriate.
6. Agents can add customer-visible replies and separate internal notes; internal notes must never appear in customer-facing responses.
7. Assignment, priority, status and escalation changes are recorded in an immutable history table.
8. Supervisors can reassign tickets, change priority with a reason and mark an escalation.
9. List APIs support filtering by status, priority, assignee, category and due/breached state.
10. Closed tickets can be reopened only through an allowed workflow with a reason.

# 6. Business rules

1. Only authorised roles can view or update a ticket; a ticket identifier is not an access credential.
2. Internal notes are restricted to authorised staff and are excluded from requester-facing endpoints.
3. A ticket must have an assigned team or an explicit unassigned queue state.
4. Priority changes recalculate due times according to a documented rule and retain the previous values in history.
5. First response time is set once when the first qualifying public reply is recorded.
6. A ticket cannot be resolved without the required resolution summary.
7. A closed ticket cannot receive ordinary updates; reopening requires an authorised action and reason.
8. SLA status is derived from timestamps and configured target durations, not manually typed by an agent.
9. All timestamps are stored consistently and displayed in the configured application timezone.
10. An escalation event must not create repeated duplicate history entries when the same action is retried.

# 7. Data model

Use the following as the initial logical model. Refine field names and relationships after discovery. Define field types, nullability, uniqueness, defaults and deletion behaviour in the data dictionary.

- Requester: synthetic contact name, email placeholder and active flag.
- AgentProfile: user, team, active status and role.
- Team: name, description and active flag.
- Ticket: reference, requester, subject, description, category, priority, status, team, assignee and lifecycle timestamps.
- TicketMessage: ticket, author, visibility (public/internal), message body and timestamp.
- SLAPolicy: priority, first-response target minutes and resolution target minutes.
- TicketHistory: ticket, field/action, old value, new value, actor, reason and timestamp.
- Escalation: ticket, escalation level, reason, assigned supervisor and timestamp.

The implementation must use Django models and migrations. Protect relational integrity with foreign keys and database constraints where appropriate. Avoid storing values that can be safely derived unless there is a documented reason and a consistency strategy.

# 8. REST API requirements

The following is an endpoint planning baseline, not a substitute for detailed API design. Confirm request fields, response shapes, status codes, filtering, pagination and permissions in an API contract.

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/v1/health/` | Basic application health response |
| GET, POST | `/api/v1/tickets/` | List or create records |
| GET, PATCH | `/api/v1/tickets/{id}/` | Retrieve or update one record |
| POST | `/api/v1/tickets/{id}/assign/` | Assign a ticket to an eligible agent or queue. |
| POST | `/api/v1/tickets/{id}/messages/` | Add a public reply or authorised internal note. |
| POST | `/api/v1/tickets/{id}/resolve/` | Resolve a ticket with a required summary. |
| POST | `/api/v1/tickets/{id}/reopen/` | Reopen an eligible ticket with a reason. |
| POST | `/api/v1/tickets/{id}/escalate/` | Create an escalation event. |
| GET | `/api/v1/tickets/metrics/` | Return role-scoped queue and SLA summary metrics. |

For every endpoint document:
- Purpose and authenticated roles.
- Path, query and request-body fields.
- Serializer validation and business-rule checks.
- Successful response and HTTP status.
- Expected validation, authentication, permission and not-found errors.
- Pagination/filtering behaviour for list endpoints.
- Whether the operation is safe to retry.

Use consistent JSON response structures. Never expose passwords, tokens, internal secrets or unnecessary personal information in API responses or logs.

# 9. Streamlit interface requirements

Build a small, functional interface using Streamlit only. It should demonstrate the workflows; it is not a second business-logic layer.

Required screens:
- Agent queue: list assigned tickets with priority, status and due-time indicators.
- Ticket detail: show requester information, conversation and permitted internal notes.
- Ticket creation: submit a new support request with required fields.
- Assignment and priority: allow permitted staff to reassign or reprioritise with a reason.
- Supervisor dashboard: filter team workload, overdue tickets and escalation queue.
- Ticket history: show a chronological audit timeline and SLA timestamps.

Interface rules:
- Use Streamlit forms for create/update operations to avoid accidental repeated submissions.
- Use `requests` or the taught Python HTTP client to call the Django API.
- Keep the API base URL in environment/configuration, not scattered through page code.
- Display API validation errors in plain language without hiding the server response details needed for debugging.
- Show loading, empty, success and failure states.
- Do not store passwords or long-lived secrets in source code.
- Do not query MySQL directly from Streamlit.
- Do not implement permissions only by hiding UI controls; enforce them again in the API.

# 10. Validation and exception scenarios

At minimum, design and record tests for:
- An agent attempts to open a ticket assigned to another team.
- A requester-facing API response accidentally includes an internal note.
- A ticket receives a public reply after it has already been resolved.
- Two agents attempt to assign the same ticket simultaneously.
- A priority change occurs after the first response has already been recorded.
- A ticket is resolved without a resolution summary.
- A closed ticket is reopened by a user without supervisor permission.
- An SLA due time has passed while the ticket is waiting in an unassigned queue.

Also cover:
- Unauthenticated request.
- Authenticated user without the required permission.
- Invalid JSON or missing required fields.
- Invalid identifier / record not found.
- Duplicate request or repeated submission.
- Database constraint violation.
- Unexpected server error with a safe client-facing response.

Do not claim tests passed unless they were actually executed. Keep test evidence in text with the command, environment, scenario, expected result and actual result.

# 11. Security and non-functional requirements

- Use Django's authentication and permission mechanisms covered in class.
- Validate all input on the server; Streamlit validation is for usability only.
- Apply object-level ownership / tenant checks wherever records belong to a user, team or organisation.
- Keep secrets in local environment variables; commit only placeholders in `.env.example`.
- Never commit real customer data, passwords, API tokens or database credentials.
- Use safe error messages and avoid exposing stack traces to end users.
- Use transactions for workflows where partial writes would leave inconsistent business state.
- Add indexes only for fields that support identified query patterns.
- Document assumptions about time zones, date formats, currency and retention.
- Keep list endpoints bounded with pagination or a documented limit.

# 12. Recommended project folder structure

The following structure shows the intended app boundaries. Implement files that are needed for that app; do not leave empty placeholder files or folders.

```text
BD-MP-03_customer-support-ticketing-and-sla-api/
├── README.md
├── .env.example
├── manage.py
├── config/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── apps/
│   ├── accounts/
│   │   ├── models.py
│   │   ├── serializers.py
│   │   ├── views.py
│   │   ├── urls.py
│   │   ├── services.py
│   │   ├── permissions.py
│   │   └── tests/
│   ├── customers/
│   │   ├── models.py
│   │   ├── serializers.py
│   │   ├── views.py
│   │   ├── urls.py
│   │   ├── services.py
│   │   ├── permissions.py
│   │   └── tests/
│   ├── teams/
│   │   ├── models.py
│   │   ├── serializers.py
│   │   ├── views.py
│   │   ├── urls.py
│   │   ├── services.py
│   │   ├── permissions.py
│   │   └── tests/
│   ├── tickets/
│   │   ├── models.py
│   │   ├── serializers.py
│   │   ├── views.py
│   │   ├── urls.py
│   │   ├── services.py
│   │   ├── permissions.py
│   │   └── tests/
│   ├── conversations/
│   │   ├── models.py
│   │   ├── serializers.py
│   │   ├── views.py
│   │   ├── urls.py
│   │   ├── services.py
│   │   ├── permissions.py
│   │   └── tests/
│   ├── sla/
│   │   ├── models.py
│   │   ├── serializers.py
│   │   ├── views.py
│   │   ├── urls.py
│   │   ├── services.py
│   │   ├── permissions.py
│   │   └── tests/
├── streamlit_app/
│   ├── app.py
│   ├── api_client.py
│   └── pages/
├── docs/
│   ├── client-brief-and-discovery.md
│   ├── requirements-and-business-rules.md
│   ├── data-model-and-dictionary.md
│   ├── api-contract.md
│   ├── architecture-and-decisions.md
│   ├── test-and-validation-report.md
│   ├── change-request.md
│   ├── setup-and-runbook.md
│   └── final-handover.md
├── tests/
├── sample_data/
└── postman/
    └── api.postman_collection.json
```

### Django project versus Django apps
- `config/` is the Django **project package**: settings, root URL configuration and deployment entry points.
- `apps/` contains the independent Django **application packages** listed above. Register each installed app in settings and include its URL configuration under the versioned API route.
- Each app should contain only the files it needs. For example, a model-only reference app does not need an artificial `services.py`; an app with business workflows should keep those workflows out of views.
- Keep Streamlit in `streamlit_app/`. It calls the DRF API over HTTP/JSON and never imports Django models or connects directly to MySQL.

The API remains the single source of truth. Keep business logic in Django apps, HTTP handling in serializers/views, and API communication in the Streamlit client module.

# 13. Delivery sequence

1. Understand the client problem and record discovery answers.
2. Define scope, user roles, requirements, business rules and acceptance criteria.
3. Draw the entity relationship model and document the API contract.
4. Create the Django project, apps, models and migrations.
5. Implement serializers, endpoints, authentication and permissions.
6. Test the API with Postman and automated tests.
7. Build the Streamlit interface that consumes the API.
8. Test complete workflows from Streamlit through the API to MySQL.
9. Record a controlled change request and test affected workflows again.
10. Prepare setup instructions, known limitations and a stakeholder demonstration.

# 14. AI Mentor — module-by-module teaching plan

| Module | What the Mentor teaches | Project evidence |
|---|---|---|
| 1. Client understanding | Business problem, stakeholders, workflow and scope | Discovery notes |
| 2. Python foundation | Functions, classes, modules, exceptions and clean code | Small isolated examples |
| 3. Database design | Entities, relationships, keys, constraints and MySQL | ER diagram and data dictionary |
| 4. Django foundation | Project, apps, settings, models, ORM and migrations | Django application |
| 5. REST API | HTTP methods, serializers, views, routes and status codes | API contract and endpoints |
| 6. Authentication and permissions | Login, roles, ownership and access boundaries | Protected API routes |
| 7. Business workflow | State transitions, transactions and validation | Core use cases |
| 8. API testing | Postman requests and automated tests | Collection and test report |
| 9. Streamlit UI | Forms, tables, filters and API client calls | Working simple interface |
| 10. Integration and handover | End-to-end checks, configuration and limitations | README and runbook |

For every module, the Mentor must explain: **What is it? Why is it needed? What does the client expect? What will we build? How does it work? What can fail? How do we verify it?** Teach one module at a time, explain unfamiliar terms, show a small example, then connect it to the project. Do not skip ahead or assume the learner already knows the framework.

# 15. Final client handover

The completed project should contain:
- A working Django REST API backed by MySQL.
- A Streamlit interface that consumes the API.
- A documented data model and API contract.
- Authentication and server-side permission enforcement appropriate to the scenario.
- Postman collection and automated tests for important business rules.
- Setup instructions, `.env.example`, synthetic sample data and known limitations.
- A short demonstration showing the main workflow and at least one rejected/invalid operation.

The project is complete when another developer can set it up from the README, understand the API and data model, run the documented checks and demonstrate the workflow without needing private credentials.

## Portfolio integrity

Describe this as an independent simulated portfolio project. Do not represent the fictional organisation as an actual employer or client, do not claim production deployment, and do not invent transaction volume, performance improvements, revenue or operational savings.

## 5. Experience-level implementation pathway (0–3 years)

### 0–1 years — implement the essential application path
Build the core Django application, stated data models, required endpoints and the documented user workflow. Start with one complete happy path, then add request validation, clear error responses and basic authentication/authorization exactly as required by the brief. Use the listed database and tools; do not create extra apps or services without a requirement.

### 1–2 years — complete integrations and correctness checks
Implement the remaining functional requirements, API contracts, relationships, serializers, permissions, transactions and integrations. Add automated tests for valid/invalid requests, role access, duplicate submissions, boundary conditions and failure responses. Verify that API behaviour and stored records remain consistent.

### 2–3 years — harden the same service
Within the existing scope, improve least-privilege access, transaction safety, idempotency where needed, query efficiency, structured logging, health checks, migration/release safety and recovery documentation. Measure performance before optimizing and record security assumptions. Do not add unrelated microservices or technologies.

### Technology tier rule
- **Core:** language, framework, database and API/interface technologies explicitly marked primary or required in this brief.
- **Supporting:** named API clients, test tools, documentation generators and local development utilities.
- **Optional stretch:** features/tools explicitly labelled optional or conditional in the brief.
- Preserve the stated application architecture and database choice; do not convert the project into a different architecture.
