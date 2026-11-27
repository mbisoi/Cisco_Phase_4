# Layered Employee API

Demonstrates separation of concerns using a FastAPI router, service, repository, SQLAlchemy model, and SQLite database.

From the `phase4` directory:

```bash
python -m pip install -r architecture_patterns/employee_app/requirements.txt
uvicorn architecture_patterns.employee_app.main:app --reload
```

Open `http://127.0.0.1:8000/docs` to try the CRUD endpoints. SQLite creates `employees.db` in the current working directory.
