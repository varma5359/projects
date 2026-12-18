# BD-MP-01 — E-Commerce Order, Inventory and Fulfilment API

## Client assignment documentation | Beginner to intermediate

**Fictional client:** HarborCart Commerce (fictional)  
**Department:** E-commerce Operations  
**Your role:** Junior Python Backend Developer  
**Project type:** Business application with REST API and a simple Streamlit interface  
**Suggested guided effort:** 20–30 hours  
**Primary stack:** Python, Django, Django REST Framework, MySQL, Streamlit, Postman, Django tests/pytest  
**Documentation:** Swagger / OpenAPI where covered in the TechPhile backend classes  
**Data:** Synthetic records only. This is a simulated portfolio engagement, not a real client deployment.

---

# 1. Project overview

HarborCart is a growing online retailer selling home, electronics and lifestyle products. Orders arrive through its website, but catalogue, stock, order status and dispatch records are maintained in separate spreadsheets. Staff sometimes accept orders for unavailable items, and customer support cannot see a consistent order timeline. The client wants a single backend service that owns the order lifecycle and a small internal interface for staff.

## 1.1 Current business situation

The operations team receives orders, checks stock manually, confirms the order, records a simulated payment outcome and passes the order to packing. Stock adjustments are not always reflected consistently. Cancelled orders and refunds are difficult to trace. The assignment is to design a reliable API-first workflow, not to connect to a real payment provider.

## 1.2 Client request

> "We need one place to manage products, stock and customer orders. Staff should know whether an order is confirmed, being packed, shipped, delivered or cancelled. Please prevent orders from reserving more stock than we actually have."

## 1.3 Business outcomes

- Maintain a searchable product catalogue and current stock quantity.
- Create orders containing multiple product lines and calculate totals on the server.
- Reserve stock safely when an order is confirmed and release it on eligible cancellation.
- Record a simulated payment result without collecting real card details.
- Track fulfilment and returns through valid status transitions.
- Give operations staff a simple Streamlit interface for the common workflows.

Do not claim that the fictional client achieved savings, faster operations or other business impact. Report only behaviour demonstrated by your implementation and tests.

# 2. Stakeholders and discovery

| Stakeholder | Responsibility | Questions to resolve |
|---|---|---|
| Business owner | Defines business rules and priorities | Which workflow is most important? What is out of scope? |
| Operations user | Performs daily transactions | What information is required before a transaction can be saved? |
| Team supervisor | Reviews exceptions and team activity | Which actions require approval? |
| Support / administrator | Manages users and configuration | How are access and audit history controlled? |
| Technical owner | Maintains the application | What are the data, security, backup and recovery expectations? |

Record answers or explicit assumptions for these discovery questions: Who creates each record? Which fields are required? Which status transitions are valid? What happens when two users attempt the same operation? Which actions require authentication or elevated permission? What should happen when input is invalid? What operational views are needed? Which actions must be audited?

# 3. Scope

**Included:** Django project and apps; MySQL relational model; DRF endpoints; validation, permissions and consistent errors; Streamlit interface consuming the API; Postman collection; automated tests; synthetic sample data; setup and handover documentation.

**Excluded:** React/Angular/Vue or other JavaScript frontend; separate HTML/CSS/JS application; real payment processing or card data; real customer data; production-scale or compliance claims; untaught tools as mandatory prerequisites.

# 4. Architecture and technology

```text
User -> Streamlit UI -> HTTP/JSON -> Django REST Framework
     -> Django business logic, validation and permissions -> MySQL
```

Streamlit is the presentation layer only. It must call the Django REST API for application data and actions. Do not connect Streamlit directly to MySQL or duplicate business rules in Streamlit. The API remains the source of truth.

Use Python, Django, DRF, MySQL, Streamlit, Postman and Django tests/pytest. Use Swagger/OpenAPI if covered in the active class notes. Do not make Redis, Celery, external payment providers, cloud services, CI/CD or Docker mandatory prerequisites unless taught.

## 4.1 Django app boundaries and responsibilities

Build this project as a modular Django codebase with **6 focused Django apps**. These are genuine business boundaries, not empty folders created to increase the app count. Each app owns its related models, serializers, API views, URLs, services, permissions and tests where those components are needed. Keep shared configuration in the Django project package.

| Django app | Responsibility and ownership |
|---|---|
| `accounts` | User profiles, authentication integration, roles and account status. |
| `catalog` | Product catalogue, categories, SKU details and product activation. |
| `inventory` | On-hand/reserved stock, stock adjustments and atomic reservation/release services. |
| `orders` | Orders, order items, pricing snapshots, order lifecycle and status history. |
| `payments` | Simulated payment attempts, payment status and refund simulation records; no real gateway. |
| `fulfilment` | Picking, packing, shipment records, delivery events and return workflow. |

### App design rules
- Keep each model in the app that owns its business lifecycle; use foreign keys for relationships across apps.
- Put cross-model workflows in a clear service function in the app that owns the workflow (for example, stock reservation belongs to `inventory`, not a Streamlit page).
- Avoid circular imports and avoid making every app import every other app. Use narrow service interfaces and Django signals only when there is a justified event-style need.
- Keep authentication and authorization enforced in DRF; app separation does not replace object-level permission checks.
- Create migrations and tests for each app that has models or business rules. Do not create an app with no meaningful responsibility.
- Do not split every model into a separate app. The goal is cohesive modules with low coupling, not maximum app count.

# 5. Functional requirements

1. Administrators can create, update, deactivate and list products; inactive products cannot be added to new orders.
2. A customer can create an order with one or more product lines. The server retrieves current prices and calculates line totals, discounts if configured, and order total; clients cannot submit a trusted total.
3. The API validates product availability and quantity before confirmation.
4. Order confirmation reserves stock in one atomic workflow. If any line cannot be reserved, the entire confirmation must fail without partial stock deductions.
5. The application records order status history with actor, timestamp and reason.
6. A simulated payment record can be marked pending, successful or failed. No real payment gateway or card data is permitted.
7. A fulfilment user can move an eligible order through picking, packed, shipped and delivered states.
8. Cancellation and return requests follow documented eligibility rules and create auditable stock/payment adjustment records where applicable.
9. Users can retrieve their own orders; staff roles can access operational views according to permissions.
10. List endpoints support search, status filters, date filters and pagination.

# 6. Business rules

1. Only active products can be ordered.
2. Quantity must be a positive whole number and must not exceed available stock.
3. The server calculates prices and totals; submitted client totals are ignored or rejected.
4. A confirmed order reserves stock exactly once; repeated confirmation requests must not reserve stock again.
5. A failed simulated payment must not silently mark an order as paid or shipped.
6. A shipped or delivered order cannot use the ordinary pre-shipment cancellation path.
7. A stock release on cancellation must not exceed the quantity previously reserved.
8. Every status transition must be checked against an explicit transition map.
9. Order history is append-only for business events; corrections are recorded as new events rather than erasing history.

# 7. Initial data model

- Product: SKU, name, category, description, unit price, active flag, created/updated timestamps.
- Inventory: product, on-hand quantity, reserved quantity, reorder threshold, last-updated timestamp.
- Customer: display name, email, phone placeholder and active flag; use synthetic identities.
- Order: customer, order number, status, subtotal, discount, total, created timestamp and updated timestamp.
- OrderItem: order, product, quantity, unit-price snapshot and line total.
- PaymentSimulation: order, simulated status, reference code, amount and processed timestamp.
- Shipment: order, carrier label, tracking placeholder, shipment status and event timestamps.
- OrderStatusHistory: order, previous status, new status, actor, reason and timestamp.

Define field types, nullability, uniqueness, defaults, relationships and deletion behaviour in a data dictionary. Implement the model using Django models and migrations. Protect relational integrity with foreign keys and constraints where appropriate.

# 8. REST API requirements

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/v1/health/` | Basic application health |
| GET, POST | `/api/v1/products/` | List or create products |
| GET, POST | `/api/v1/orders/` | List or create orders |
| GET, PATCH | `/api/v1/orders/{id}/` | Retrieve or update an order |
| POST | `/api/v1/orders/{id}/confirm/` | Validate and reserve stock atomically. |
| POST | `/api/v1/orders/{id}/cancel/` | Cancel an eligible order and release its reservation. |
| POST | `/api/v1/orders/{id}/simulate-payment/` | Record a safe simulated payment outcome. |
| POST | `/api/v1/orders/{id}/ship/` | Create shipment and advance fulfilment state. |
| GET | `/api/v1/products/` | Search active products and available stock. |

For every endpoint document its purpose, allowed roles, request fields, serializer validation, success response/status, expected errors, filtering/pagination and retry behaviour. Use consistent JSON responses. Never expose passwords, tokens or secrets.

# 9. Streamlit interface requirements

Build a simple, functional interface using Streamlit only:
- Product catalogue: search, view product details and available stock; admin-only product maintenance.
- Create order: choose a synthetic customer, add multiple products and quantities, review server-calculated totals, then submit.
- Order operations: filter orders by status/date and open a detail view with line items and status history.
- Payment simulation: select a clearly labelled test outcome (success/failure); never enter card details.
- Fulfilment: view eligible orders and perform allowed pick/pack/ship/deliver transitions.
- Inventory view: inspect on-hand, reserved and available quantity; show low-stock indicators.

Use Streamlit forms for create/update operations, a Python HTTP client to call the API, and one configured API base URL. Display loading, empty, success and failure states. Never store credentials in source code. Do not query MySQL directly from Streamlit. Do not implement permissions only by hiding UI controls; enforce them in the API.

# 10. Validation and exception scenarios

Design tests for:
- Two requests attempt to reserve the last available unit at the same time; stock must not become negative.
- A multi-line order has sufficient stock for some items but not all; confirmation must roll back fully.
- A user repeats the confirm request after a timeout; no duplicate reservation or status event should be created.
- An inactive product is included in a submitted order.
- A client submits a manipulated unit price or order total.
- An order is cancelled after it has already shipped.
- A payment simulation fails but a user attempts to ship the order.
- A return quantity is greater than the originally purchased quantity.

Also test unauthenticated requests, insufficient permissions, missing/invalid fields, not-found records, repeated submissions, database constraint violations and safe server-error handling. Record command, environment, scenario, expected result and actual result. Do not claim tests passed unless executed.

# 11. Security and non-functional requirements

- Use Django authentication and permission mechanisms covered in class.
- Validate all input on the server.
- Apply object ownership/team checks where records are scoped.
- Keep secrets in environment variables and commit placeholders only in `.env.example`.
- Never commit real personal data, passwords, tokens or database credentials.
- Use safe error messages; do not expose stack traces to end users.
- Use transactions where partial writes would leave inconsistent business state.
- Add indexes only for identified query patterns.
- Document assumptions about time zones, date formats, currency and retention.
- Bound list endpoints with pagination or a documented limit.

# 12. Recommended project folder structure

The following structure shows the intended app boundaries. Implement files that are needed for that app; do not leave empty placeholder files or folders.

```text
BD-MP-01_e-commerce-order-inventory-and-fulfilment-api/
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
│   ├── payments/
│   │   ├── models.py
│   │   ├── serializers.py
│   │   ├── views.py
│   │   ├── urls.py
│   │   ├── services.py
│   │   ├── permissions.py
│   │   └── tests/
│   ├── fulfilment/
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
2. Define scope, roles, requirements, business rules and acceptance criteria.
3. Draw the entity relationship model and document the API contract.
4. Create Django project, apps, models and migrations.
5. Implement serializers, endpoints, authentication and permissions.
6. Test the API with Postman and automated tests.
7. Build the Streamlit interface that consumes the API.
8. Test workflows from Streamlit through the API to MySQL.
9. Record a controlled change request and regression checks.
10. Prepare setup instructions, limitations and a stakeholder demonstration.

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

For every module explain: **What is it? Why is it needed? What does the client expect? What will we build? How does it work? What can fail? How do we verify it?** Teach one module at a time, define unfamiliar terms, show a small example and connect it to this project.

# 15. Final client handover

Deliver a working Django REST API backed by MySQL, a Streamlit interface that consumes the API, documented data model and API contract, server-side authentication/permissions, Postman collection, automated tests, setup instructions, `.env.example`, synthetic sample data and known limitations. Another developer should be able to follow the README, run the documented checks and demonstrate the workflow without private credentials.

## Portfolio integrity

Describe this as an independent simulated portfolio project. Do not represent the fictional organisation as an actual employer or client, claim production deployment, or invent transaction volume, performance improvements, revenue or operational savings.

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
