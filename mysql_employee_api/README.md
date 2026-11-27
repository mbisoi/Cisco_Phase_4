# MySQL Employee CRUD API

A layered FastAPI application using SQLAlchemy, MySQL, Pydantic validation, and Alembic. It includes create, list, get, update, and delete endpoints. MySQL server installation is intentionally not covered here.

## Configure and run

1. Create a MySQL database named `employeecrud` using your local MySQL setup.
2. Copy `.env.example` to `.env` and replace `CHANGE_ME` locally. Never commit `.env`.
3. From this folder, install dependencies and apply migrations:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
alembic upgrade head
uvicorn app.main:app --reload
```

Open `http://127.0.0.1:8000/docs` for Swagger UI. `POST` and `PUT` use `name`, `salary`, and `department`; `DELETE` returns 204. Set `DATABASE_URL` in the environment to override `.env`.

## Migration workflow

After changing SQLAlchemy models, generate and review a migration with `alembic revision --autogenerate -m "describe change"`, then apply it using `alembic upgrade head`. `alembic downgrade -1` reverts the latest revision when its downgrade is safe. Review generated migrations before applying them, especially data-destructive changes.
