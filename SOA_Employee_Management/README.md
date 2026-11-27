# SOA Employee Management

Four independent FastAPI services communicate over HTTP. Start each command from the `phase4` directory in a separate terminal:

```bash
python -m pip install -r SOA_Employee_Management/requirements.txt
uvicorn SOA_Employee_Management.department_service.main:app --reload --port 8002
uvicorn SOA_Employee_Management.notification_service.main:app --reload --port 8004
uvicorn SOA_Employee_Management.payroll_service.main:app --reload --port 8003
uvicorn SOA_Employee_Management.employee_service.main:app --reload --port 8001
```

Swagger UIs are at `/docs` on each port. Employee registration validates the department, stores its demo record in memory, then attempts a notification. Payroll is a standalone calculation service.
