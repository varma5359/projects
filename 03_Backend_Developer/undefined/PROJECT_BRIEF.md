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

## 1.3 Business outcomes the application must support

- Maintain a searchable product catalogue and current stock quantity.
- Create orders containing multiple product lines and calculate totals on the server.
- Reserve stock safely when an order is confirmed and release it on eligible cancellation.
- Record a simulated payment result without collecting real card details.
- Track fulfilment and returns through valid status transitions.
- Give operations staff a simple Streamlit interface for the common workflows.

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

# 7. Data model

Use the following as the initial logical model. Refine field names and relationships after discovery. Define field types, nullability, uniqueness, defaults and deletion behaviour in the data dictionary.

- Product: SKU, name, category, description, unit price, active flag, created/updated timestamps.
- Inventory: product, on-hand quantity, reserved quantity, reorder threshold, last-updated timestamp.
- Customer: display name, email, phone placeholder and active flag; use synthetic identities.
- Order: customer, order number, status, subtotal, discount, total, created timestamp and updated timestamp.
- OrderItem: order, product, quantity, unit-price snapshot and line total.
- PaymentSimulation: order, simulated status, reference code, amount and processed timestamp.
- Shipment: order, carrier label, tracking placeholder, shipment status and event timestamps.
- OrderStatusHistory: order, previous status, new status, actor, reason and timestamp.

The implementation must use Django models and migrations. Protect relational integrity with foreign keys and database constraints where appropriate. Avoid storing values that can be safely derived unless there is a documented reason and a consistency strategy.

# 8. REST API requirements

The following is an endpoint planning baseline, not a substitute for detailed API design. Confirm request fields, response shapes, status codes, filtering, pagination and permissions in an API contract.

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/v1/health/` | Basic application health response |
| GET, POST | `/api/v1/orders/` | List or create records |
| GET, PATCH | `/api/v1/orders/{id}/` | Retrieve or update one record |
| POST | `/api/v1/orders/{id}/confirm/` | Validate and reserve stock atomically. |
| POST | `/api/v1/orders/{id}/cancel/` | Cancel an eligible order and release its reservation. |
| POST | `/api/v1/orders/{id}/simulate-payment/` | Record a safe simulated payment outcome. |
| POST | `/api/v1/orders/{id}/ship/` | Create shipment and advance fulfilment state. |
| GET | `/api/v1/products/` | Search active products and available stock. |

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
- Product catalogue: search, view product details and available stock; admin-only product maintenance.
- Create order: choose a synthetic customer, add multiple products and quantities, review server-calculated totals, then submit.
- Order operations: filter orders by status/date and open a detail view with line items and status history.
- Payment simulation: select a clearly labelled test outcome (success/failure); never enter card details.
- Fulfilment: view eligible orders and perform allowed pick/pack/ship/deliver transitions.
- Inventory view: inspect on-hand, reserved and available quantity; show low-stock indicators.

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
- Two requests attempt to reserve the last available unit at the same time; stock must not become negative.
- A multi-line order has sufficient stock for some items but not all; confirmation must roll back fully.
- A user repeats the confirm request after a timeout; no duplicate reservation or status event should be created.
- An inactive product is included in a submitted order.
- A client submits a manipulated unit price or order total.
- An order is cancelled after it has already shipped.
- A payment simulation fails but a user attempts to ship the order.
- A return quantity is greater than the originally purchased quantity.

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

```text
undefined/
├── README.md
├── .env.example
├── manage.py
├── config/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── apps/
│   ├── undefined/
│   │   ├── models.py
│   │   ├── serializers.py
│   │   ├── views.py
│   │   ├── urls.py
│   │   ├── permissions.py
│   │   ├── services.py
│   │   └── tests/
│   └── accounts/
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
    └── undefined-api.postman_collection.json
```

Adapt the structure to the project and the class topics. Do not create empty folders to satisfy a diagram. Keep business logic in Django services/models, HTTP handling in API views/serializers, and API communication in the Streamlit client module.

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
