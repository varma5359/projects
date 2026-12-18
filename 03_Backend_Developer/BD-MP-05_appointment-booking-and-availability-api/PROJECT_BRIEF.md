# BD-MP-05 — Appointment Booking and Availability API

## Client assignment documentation | Beginner to intermediate

**Fictional client:** ClearPath Care Network (fictional)  
**Department:** Scheduling and Service Operations  
**Your role:** Junior Python Backend Developer  
**Project type:** Business application with REST API and a simple Streamlit interface  
**Suggested guided effort:** 20–30 hours  
**Primary stack:** Python, Django, Django REST Framework, MySQL, Streamlit, Postman, Django tests/pytest  
**Documentation:** Swagger / OpenAPI where covered in the TechPhile backend classes  
**Data:** Synthetic records only. This is a simulated portfolio engagement, not a real client deployment.

---

# 1. Project overview

ClearPath Care Network is a fictional group of service clinics with multiple providers and appointment types. Staff currently manage availability in shared calendars. Double bookings, unclear cancellation rules and inconsistent slot durations create avoidable scheduling work. The client needs a backend booking service and a simple Streamlit interface for reception staff and customers using synthetic data.

## 1.1 Current business situation

A provider defines working hours and unavailable periods. A customer selects a service, provider and available time slot, then creates or cancels a booking. The system must prevent overlapping confirmed appointments. The project is a scheduling simulation only: no real patient records, medical details, clinical advice or live reminders are required.

## 1.2 Client request

> "Customers should only see slots that are actually available. If two people try to book the same time, only one booking should succeed. Staff need a clear view of the day's schedule and a safe way to cancel or reschedule."

## 1.3 Business outcomes the application must support

- Maintain provider profiles, service durations and availability windows.
- Generate bookable slots using documented rules.
- Create, cancel and reschedule appointments with safe validation.
- Prevent overlapping bookings for the same provider.
- Track booking status and change history.
- Provide Streamlit screens for availability search and reception scheduling.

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
| `accounts` | User profiles, authentication integration and role assignments. |
| `providers` | Provider profiles, specialties, service assignments and active status. |
| `services` | Bookable service definitions, duration, buffers and service configuration. |
| `availability` | Recurring working windows, leave, breaks, exceptions and slot-generation rules. |
| `appointments` | Bookings, booking lifecycle, rescheduling, cancellation and appointment history. |
| `notifications` | Notification preferences and simulated booking/reminder event records; no external delivery provider required. |

### App design rules
- Keep each model in the app that owns its business lifecycle; use foreign keys for relationships across apps.
- Put cross-model workflows in a clear service function in the app that owns the workflow (for example, stock reservation belongs to `inventory`, not a Streamlit page).
- Avoid circular imports and avoid making every app import every other app. Use narrow service interfaces and Django signals only when there is a justified event-style need.
- Keep authentication and authorization enforced in DRF; app separation does not replace object-level permission checks.
- Create migrations and tests for each app that has models or business rules. Do not create an app with no meaningful responsibility.
- Do not split every model into a separate app. The goal is cohesive modules with low coupling, not maximum app count.

# 5. Functional requirements

1. Administrators can create providers and service types with duration and active status.
2. A provider's weekly availability is stored as recurring working windows or an explicitly simplified schedule model.
3. Unavailable periods such as leave or breaks can be recorded and excluded from bookable slots.
4. The API returns available slots for a provider, service and date range.
5. A customer can create an appointment using a currently available slot.
6. The server rechecks availability at booking time; a slot shown earlier may no longer be available.
7. A booking can be cancelled according to a documented cutoff rule and cancellation reason.
8. Rescheduling must validate the new slot before releasing the old confirmed booking, so a failed reschedule does not lose the original booking.
9. Reception staff can search bookings by date, provider, status and synthetic customer reference.
10. The system records who created, changed or cancelled a booking and when.

# 6. Business rules

1. A booking must have a valid provider, service, customer reference, start and end time.
2. Appointment duration is derived from the service configuration, not trusted from a client-submitted end time.
3. A provider cannot have overlapping confirmed appointments unless an explicit capacity rule is documented.
4. A slot must fit fully within a provider's available window and must not overlap an unavailable period.
5. Store timestamps consistently; document the timezone used for display and slot generation.
6. A cancelled appointment does not block the slot after cancellation is committed.
7. Rescheduling must be atomic from the user's perspective: preserve the original booking if the new slot cannot be reserved.
8. Repeated booking submissions must not create duplicate appointments.
9. Only authorised staff can override normal cancellation rules, and the reason is recorded.
10. Do not collect clinical notes, diagnoses or sensitive health information in this learning application.

# 7. Data model

Use the following as the initial logical model. Refine field names and relationships after discovery. Define field types, nullability, uniqueness, defaults and deletion behaviour in the data dictionary.

- Provider: display name, specialty label, active status and timezone.
- ServiceType: name, duration minutes, buffer minutes and active flag.
- AvailabilityWindow: provider, weekday/date, start time, end time and effective date range.
- UnavailablePeriod: provider, start/end datetime, reason category and created_by.
- Customer: synthetic reference, display name and contact placeholder.
- Appointment: reference, provider, service, customer, start/end datetime, status and created/updated timestamps.
- AppointmentHistory: appointment, action, previous/new values, actor, reason and timestamp.

The implementation must use Django models and migrations. Protect relational integrity with foreign keys and database constraints where appropriate. Avoid storing values that can be safely derived unless there is a documented reason and a consistency strategy.

# 8. REST API requirements

The following is an endpoint planning baseline, not a substitute for detailed API design. Confirm request fields, response shapes, status codes, filtering, pagination and permissions in an API contract.

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/v1/health/` | Basic application health response |
| GET, POST | `/api/v1/appointments/` | List or create records |
| GET, PATCH | `/api/v1/appointments/{id}/` | Retrieve or update one record |
| GET | `/api/v1/availability/` | Search available slots by provider, service and date range. |
| POST | `/api/v1/appointments/` | Create a booking after server-side availability recheck. |
| POST | `/api/v1/appointments/{id}/cancel/` | Cancel an eligible appointment with a reason. |
| POST | `/api/v1/appointments/{id}/reschedule/` | Move a booking to a newly validated slot. |
| GET | `/api/v1/providers/{id}/schedule/` | Return provider schedule for authorised staff. |
| POST | `/api/v1/providers/{id}/unavailable-periods/` | Record provider leave or unavailable time. |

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
- Availability search: select service, provider and date range, then show available slots returned by the API.
- Book appointment: enter synthetic customer details and confirm a selected slot.
- Reception schedule: view appointments by provider and day.
- Appointment detail: inspect booking status and history.
- Cancel/reschedule: collect reason, request the API action and show the resulting status.
- Provider setup: authorised staff manage service assignments and unavailable periods.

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
- Two users attempt to book the same provider and time slot at nearly the same time.
- A requested slot starts before or ends after a provider's availability window.
- A booking overlaps an unavailable period.
- A service duration changes after future appointments have already been created.
- A user attempts to cancel an already cancelled appointment.
- A reschedule request targets an occupied slot; the original booking must remain unchanged.
- A booking is submitted with a past date/time.
- A date boundary or daylight-saving/timezone conversion changes the displayed local time.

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
BD-MP-05_appointment-booking-and-availability-api/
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
│   ├── providers/
│   │   ├── models.py
│   │   ├── serializers.py
│   │   ├── views.py
│   │   ├── urls.py
│   │   ├── services.py
│   │   ├── permissions.py
│   │   └── tests/
│   ├── services/
│   │   ├── models.py
│   │   ├── serializers.py
│   │   ├── views.py
│   │   ├── urls.py
│   │   ├── services.py
│   │   ├── permissions.py
│   │   └── tests/
│   ├── availability/
│   │   ├── models.py
│   │   ├── serializers.py
│   │   ├── views.py
│   │   ├── urls.py
│   │   ├── services.py
│   │   ├── permissions.py
│   │   └── tests/
│   ├── appointments/
│   │   ├── models.py
│   │   ├── serializers.py
│   │   ├── views.py
│   │   ├── urls.py
│   │   ├── services.py
│   │   ├── permissions.py
│   │   └── tests/
│   ├── notifications/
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
