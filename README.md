# Cisco Phase 4

Python examples for architecture, OOP, SOLID, design patterns, request tracing, database design, and OpenAPI-first development.

## Lessons

- `architecture_patterns/employee_app`: Layered FastAPI CRUD application (router, service, repository, SQLAlchemy/SQLite).
- `SOA_Employee_Management`: Four REST services for employees, departments, payroll, and notifications.
- `microservice_architecture`: Employee, department, payroll, and API gateway services.
- `OOPS_SOLID`: Runnable inheritance, overriding, abstraction, polymorphism, and SOLID examples.
- `Design_Patterns`: Singleton, simple factory, and MVC examples.
- `logging_trace_id`: FastAPI request logging with a per-request trace ID.
- `database_lessons`: SQL command groups and normalization (2NF/3NF) notes; no database setup commands are run.
- `mysql_employee_api`: Layered FastAPI + SQLAlchemy + MySQL CRUD API and Alembic migrations.
- `openapi_first`: OpenAPI contract and a FastAPI implementation.

MySQL and MongoDB installation guides are intentionally omitted. SQL lessons and the MySQL-backed CRUD project are included; MongoDB remains only as a dummy repository option in the factory example.

## Setup

Use Python 3.10 or newer. From this directory, create and activate a virtual environment, then install the combined dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

On Windows, activate with `.venv\\Scripts\\activate`. Individual lesson folders also include focused `requirements.txt` files. Run Uvicorn commands from the `phase4` directory unless the example says otherwise.

See each project folder for its run commands and local API endpoints.
