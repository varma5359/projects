# BD-MP-04 — Warehouse Inventory and Shipment Tracking Backend

## Client assignment documentation | Beginner to intermediate

**Fictional client:** PineBridge Distribution (fictional)  
**Department:** Warehouse and Logistics Operations  
**Your role:** Junior Python Backend Developer  
**Project type:** Business application with REST API and a simple Streamlit interface  
**Suggested guided effort:** 20–30 hours  
**Primary stack:** Python, Django, Django REST Framework, MySQL, Streamlit, Postman, Django tests/pytest  
**Documentation:** Swagger / OpenAPI where covered in the TechPhile backend classes  
**Data:** Synthetic records only. This is a simulated portfolio engagement, not a real client deployment.

---

# 1. Project overview

PineBridge Distribution operates a fictional warehouse supplying products to retail branches. Stock is recorded in spreadsheets and movement events are sometimes overwritten instead of recorded. The operations manager needs an auditable stock ledger, picking and packing workflow, shipment events and a simple Streamlit operations console.

## 1.1 Current business situation

Products arrive at a warehouse, are placed in storage locations, picked for an order, packed and dispatched. Returns may be inspected and either restocked or marked damaged. The client wants to know the current stock position and the movement history that explains how the quantity changed. The project uses simulated orders and shipment events; it does not connect to a carrier.

## 1.2 Client request

> "We need to know what stock is available in each warehouse location, who moved it and why. Dispatch staff should only ship orders that have been picked and packed, and every movement must be traceable."

## 1.3 Business outcomes the application must support

- Track stock by product and warehouse location.
- Record receipts, transfers, picks, dispatches, adjustments and returns as ledger events.
- Prevent invalid stock movements and negative available quantity.
- Manage picking, packing and shipment status transitions.
- Provide an auditable history for stock and shipment events.
- Give warehouse staff a simple Streamlit workflow interface.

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
| `accounts` | User profiles, authentication integration and warehouse role assignments. |
| `warehouses` | Warehouse locations, zones, bins and operational configuration. |
| `catalog` | Products, SKUs, units of measure and item attributes. |
| `inventory` | Stock balances, immutable movement ledger, reservations and reconciliation. |
| `orders` | Inbound/outbound orders, order lines, picking tasks and packing confirmation. |
| `shipments` | Dispatch records, carrier references, shipment status and tracking events. |

### App design rules
- Keep each model in the app that owns its business lifecycle; use foreign keys for relationships across apps.
- Put cross-model workflows in a clear service function in the app that owns the workflow (for example, stock reservation belongs to `inventory`, not a Streamlit page).
- Avoid circular imports and avoid making every app import every other app. Use narrow service interfaces and Django signals only when there is a justified event-style need.
- Keep authentication and authorization enforced in DRF; app separation does not replace object-level permission checks.
- Create migrations and tests for each app that has models or business rules. Do not create an app with no meaningful responsibility.
- Do not split every model into a separate app. The goal is cohesive modules with low coupling, not maximum app count.

# 5. Functional requirements

1. Administrators can manage products, warehouses and storage locations.
2. A goods receipt records product, destination location, quantity, source reference and receiving user.
3. A stock transfer records source location, destination location, product and quantity; source and destination must differ.
4. A stock adjustment requires a reason and an authorised role.
5. A picking task reserves or allocates stock from a valid location according to the defined rule.
6. A packing action is allowed only after the required picking quantities are confirmed.
7. A shipment can be dispatched only after packing is complete and the dispatch record is created.
8. Shipment tracking events can be recorded manually as simulated events such as dispatched, in_transit, delivered or exception.
9. A return is inspected and classified as restockable or damaged before any inventory quantity is changed.
10. The API exposes current stock and a chronological movement ledger with filters by product, location, type and date.

# 6. Business rules

1. Every stock-changing action creates a ledger entry; do not overwrite or delete historical movements.
2. Available stock is derived from on-hand less reserved/allocated quantities according to the documented model.
3. A movement quantity must be positive and the source must have sufficient available quantity.
4. A transfer must reduce the source and increase the destination within one database transaction.
5. A movement cannot move stock between different products or invalid locations.
6. A dispatched shipment cannot return to the packing state through an ordinary status update.
7. A return does not increase sellable stock until inspection marks it restockable.
8. Damaged returned goods are recorded separately and excluded from available stock.
9. Manual stock adjustment requires a reason and elevated permission.
10. Repeated receipt/transfer requests must be protected against duplicate processing using a unique reference.

# 7. Data model

Use the following as the initial logical model. Refine field names and relationships after discovery. Define field types, nullability, uniqueness, defaults and deletion behaviour in the data dictionary.

- Product: SKU, name, category, unit of measure and active flag.
- Warehouse: code, name, address label and active flag.
- Location: warehouse, location code, zone and active flag.
- InventoryBalance: product, location, on-hand quantity and reserved quantity (if maintained as a projection).
- StockMovement: product, movement type, source location, destination location, quantity, reference, actor, reason and timestamp.
- PickTask: order reference, status, assigned picker and created timestamp.
- PickLine: pick task, product, source location, requested quantity and picked quantity.
- Shipment: order reference, status, packed_by, dispatched_at and delivery timestamp.
- ShipmentEvent: shipment, event type, description, recorded_by and timestamp.
- ReturnInspection: return reference, product, quantity, condition, disposition and inspected_by.

The implementation must use Django models and migrations. Protect relational integrity with foreign keys and database constraints where appropriate. Avoid storing values that can be safely derived unless there is a documented reason and a consistency strategy.

# 8. REST API requirements

The following is an endpoint planning baseline, not a substitute for detailed API design. Confirm request fields, response shapes, status codes, filtering, pagination and permissions in an API contract.

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/v1/health/` | Basic application health response |
| GET, POST | `/api/v1/stock-movements/` | List or create records |
| GET, PATCH | `/api/v1/stock-movements/{id}/` | Retrieve or update one record |
| POST | `/api/v1/receipts/` | Record incoming stock against a warehouse location. |
| POST | `/api/v1/transfers/` | Move stock between locations atomically. |
| POST | `/api/v1/adjustments/` | Record an authorised stock correction with a reason. |
| POST | `/api/v1/pick-tasks/{id}/confirm/` | Confirm picked quantities and update allocation. |
| POST | `/api/v1/shipments/{id}/dispatch/` | Dispatch a fully packed shipment. |
| POST | `/api/v1/returns/{id}/inspect/` | Record inspection and disposition of returned stock. |
| GET | `/api/v1/inventory/balances/` | View current stock by product and location. |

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
- Warehouse overview: choose a warehouse and view stock by location.
- Goods receipt: record incoming stock using a unique source reference.
- Stock transfer: select source and destination locations and quantity.
- Movement ledger: search and filter stock movement history.
- Picking and packing: view assigned tasks and confirm quantities.
- Shipment board: update simulated shipment events through permitted transitions.
- Returns inspection: classify returned items as restockable or damaged.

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
- A transfer attempts to move more units than are available at the source.
- A transfer uses the same source and destination location.
- Two users attempt to dispatch or allocate the same stock concurrently.
- A receipt request is retried after a network timeout.
- A return is marked restockable before inspection is completed.
- A damaged return is accidentally added to sellable inventory.
- A shipment is dispatched before all pick lines are confirmed.
- A stock correction is submitted without a reason or by an unauthorised user.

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
BD-MP-04_warehouse-inventory-and-shipment-tracking-backend/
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
│   ├── warehouses/
│   │   ├── models.py
│   │   ├── serializers.py
│   │   ├── views.py
│   │   ├── urls.py
│   │   ├── services.py
│   │   ├── permissions.py
│   │   └── tests/
│   ├── catalog/
│   │   ├── models.py
│   │   ├── serializers.py
│   │   ├── views.py
│   │   ├── urls.py
│   │   ├── services.py
│   │   ├── permissions.py
│   │   └── tests/
│   ├── inventory/
│   │   ├── models.py
│   │   ├── serializers.py
│   │   ├── views.py
│   │   ├── urls.py
│   │   ├── services.py
│   │   ├── permissions.py
│   │   └── tests/
│   ├── orders/
│   │   ├── models.py
│   │   ├── serializers.py
│   │   ├── views.py
│   │   ├── urls.py
│   │   ├── services.py
│   │   ├── permissions.py
│   │   └── tests/
│   ├── shipments/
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
