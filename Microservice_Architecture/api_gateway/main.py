import requests
from fastapi import FastAPI, HTTPException

app = FastAPI(title="Employee API Gateway")
EMPLOYEE_URL = "http://127.0.0.1:8001"
DEPARTMENT_URL = "http://127.0.0.1:8002"
PAYROLL_URL = "http://127.0.0.1:8003"


def forward_get(url: str):
    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()
    except requests.HTTPError as exc:
        status_code = exc.response.status_code if exc.response is not None else 502
        try:
            detail = exc.response.json().get("detail", "Upstream request failed")
        except (AttributeError, ValueError):
            detail = "Upstream request failed"
        raise HTTPException(status_code=status_code, detail=detail) from exc
    except requests.RequestException as exc:
        raise HTTPException(status_code=502, detail="Upstream service unavailable") from exc
    return response.json()


@app.get("/")
def home():
    return {"message": "API Gateway Running"}


@app.get("/employees/{employee_id}")
def get_employee(employee_id: int):
    return forward_get(f"{EMPLOYEE_URL}/employees/{employee_id}")


@app.get("/departments/{department_id}")
def get_department(department_id: int):
    return forward_get(f"{DEPARTMENT_URL}/departments/{department_id}")


@app.get("/payroll/{employee_id}")
def get_payroll(employee_id: int):
    return forward_get(f"{PAYROLL_URL}/payroll/{employee_id}")
