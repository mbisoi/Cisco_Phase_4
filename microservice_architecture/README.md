# Microservice Architecture

This example has four separately run services. Data is in memory and resets when a service restarts. Start each command from `phase4` in a separate terminal:

```bash
python -m pip install -r microservice_architecture/requirements.txt
uvicorn microservice_architecture.employee_service.main:app --reload --port 8001
uvicorn microservice_architecture.department_service.main:app --reload --port 8002
uvicorn microservice_architecture.payroll_service.main:app --reload --port 8003
uvicorn microservice_architecture.api_gateway.main:app --reload --port 8000
```

Gateway routes: `/employees/{employee_id}`, `/departments/{department_id}`, and `/payroll/{employee_id}`. Direct service documentation is available at each service's `/docs` endpoint.
