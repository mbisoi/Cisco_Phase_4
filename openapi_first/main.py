from fastapi import FastAPI, status
from pydantic import BaseModel, Field

app = FastAPI(title="Employee Management API", version="1.0.0")


class EmployeeCreate(BaseModel):
    name: str = Field(min_length=1)
    department: str
    salary: float = Field(ge=0)


class Employee(EmployeeCreate):
    id: int


employees = [
    Employee(id=101, name="Rahul", department="IT", salary=50000),
    Employee(id=102, name="Priya", department="HR", salary=60000),
]


@app.get("/employees", response_model=list[Employee], operation_id="getEmployees")
def get_employees():
    return employees


@app.post(
    "/employees",
    response_model=Employee,
    status_code=status.HTTP_201_CREATED,
    operation_id="createEmployee",
)
def create_employee(employee_create: EmployeeCreate):
    employee = Employee(
        id=max((existing.id for existing in employees), default=100) + 1,
        **employee_create.model_dump(),
    )
    employees.append(employee)
    return employee
