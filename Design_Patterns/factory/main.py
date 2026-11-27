from fastapi import FastAPI, HTTPException

from .factory_demo import EmployeeService, RepositoryFactory

app = FastAPI(title="Repository Factory Demo")


@app.get("/employees/{db_type}")
def get_employees(db_type: str):
    try:
        repository = RepositoryFactory.create_repository(db_type)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    service = EmployeeService(repository)
    return {"database": db_type, "employees": service.get_employees()}
