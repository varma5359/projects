# Backend Developer — Five Detailed Client Assignment Projects

**Audience:** Freshers and developers with 0–1 year of experience.  
**Learning approach:** The AI Mentor teaches each project module by module, starting with the business workflow and gradually introducing the backend concepts.

These are fictional, industry-simulated client assignments. Each project asks the learner to build a Django REST API backed by MySQL and a small Streamlit interface that consumes the API.

## Standard technology stack

| Layer / responsibility | Technology | Usage |
|---|---|---|
| Programming | Python | Functions, OOP, modules, exceptions and application logic |
| Backend framework | Django | Project structure, apps, models, ORM, migrations and authentication |
| REST API | Django REST Framework | Serializers, views, routes, permissions and JSON responses |
| Database | MySQL | Relational persistence, relationships, constraints and indexes |
| Frontend | **Streamlit only** | Simple forms, tables, filters and workflow screens |
| API testing | Postman | Manual endpoint and error-case testing |
| Automated tests | Django tests / pytest | Business-rule, API and integration checks |
| API documentation | Swagger / OpenAPI | Endpoint contract where covered in class |

### Frontend rule

**Streamlit is the only frontend framework for these five projects.** It must communicate with Django REST Framework through HTTP/JSON API calls. Streamlit must not connect directly to MySQL or duplicate backend business rules.

Do not introduce React, Angular, Vue, Next.js, separate HTML/CSS/JavaScript frontends or another frontend framework. Keep the UI simple and focus learning time on Python backend development.

### Django multi-app architecture standard

Each Backend Developer project must use multiple focused Django apps where the domain has distinct responsibilities. The five projects specify **six apps each** (with responsibilities defined in each project brief). This is a learning target for these realistic business domains, not a rule to split every model into a separate app. Apps must have clear ownership, limited coupling, meaningful tests and explicit API boundaries. The AI Mentor should explain why each app exists and how data moves between apps before implementation.

### Curriculum alignment

The TechPhile Backend Developer class notes remain the source of truth. Core topics include Python, Django, DRF, relational database design, API development, authentication/permissions, Postman, automated testing, API documentation and application setup. If a tool or advanced topic has not yet been taught to a cohort, the Mentor must label it optional/stretch or use the taught alternative. Docker, Redis, Celery, cloud services, CI/CD, external payment gateways and production integrations are not mandatory prerequisites.

## Project catalogue

| ID | Fictional client | Project | Main backend learning |
|---|---|---|---|
| BD-MP-01 | HarborCart Commerce | E-Commerce Order, Inventory and Fulfilment API | CRUD, relational models, order workflow, transactions and stock reservation |
| BD-MP-02 | CloudHarbor Workspace | Multi-Tenant SaaS Subscription and Billing API | Tenant isolation, memberships, permissions and subscription lifecycle |
| BD-MP-03 | Northstar Help Services | Customer Support Ticketing and SLA Management API | Roles, assignment, status workflow, messages and SLA rules |
| BD-MP-04 | PineBridge Distribution | Warehouse Inventory and Shipment Tracking Backend | Stock ledger, atomic movements, picking, packing and shipment events |
| BD-MP-05 | ClearPath Care Network | Appointment Booking and Availability API | Availability, date/time handling, booking conflicts and safe rescheduling |

## Detailed client assignment documents

1. [BD-MP-01 — E-Commerce Order, Inventory and Fulfilment API](BD-MP-01_e-commerce-order-inventory-and-fulfilment-api/PROJECT_BRIEF.md)
2. [BD-MP-02 — Multi-Tenant SaaS Subscription and Billing API](BD-MP-02_multi-tenant-saas-subscription-and-billing-api/PROJECT_BRIEF.md)
3. [BD-MP-03 — Customer Support Ticketing and SLA Management API](BD-MP-03_customer-support-ticketing-and-sla-api/PROJECT_BRIEF.md)
4. [BD-MP-04 — Warehouse Inventory and Shipment Tracking Backend](BD-MP-04_warehouse-inventory-and-shipment-tracking-backend/PROJECT_BRIEF.md)
5. [BD-MP-05 — Appointment Booking and Availability API](BD-MP-05_appointment-booking-and-availability-api/PROJECT_BRIEF.md)

## Common application architecture

```text
Streamlit UI
    |
    | HTTP requests / JSON
    v
Django REST Framework
    |
    v
Django models, validation, permissions and business logic
    |
    v
MySQL
```

The API is the source of truth. Streamlit is a simple user interface, not a second backend. All validation, authentication, authorisation, transaction handling and business rules must be enforced by Django/DRF.

## Common project expectations

Every project brief explains:
- Fictional client background and the current business problem.
- Client request, stakeholder roles and discovery questions.
- Scope, exclusions, functional requirements and business rules.
- Initial data model and API endpoint planning.
- Streamlit screens and frontend behaviour.
- Validation, exception, security and edge-case requirements.
- Recommended source-code and documentation structure.
- Delivery sequence and AI Mentor module-by-module teaching plan.
- Final handover and portfolio integrity boundaries.

## AI Mentor teaching rule

The Mentor must teach the project one module at a time in beginner-friendly language. For each topic it should explain: what it is, why it is needed, what the client expects, what the learner will build, how it works, what can fail and how to verify it. It must not assume knowledge of Django/DRF/Streamlit that has not been taught, and must not claim that code or tests were executed when they were not.

## Project boundaries

- These are admin-curated learning assignments, not student packs, trainer packs or grading rubrics.
- Scenarios are fictional and all sample data must be synthetic or properly licensed.
- Do not use real payment details, real customer data, private credentials or live patient information.
- Do not claim a simulated application is a production client deployment.
- Resume claims must reflect only work the learner actually built and verified.
