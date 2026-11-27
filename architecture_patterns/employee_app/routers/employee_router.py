from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from ..database.connection import get_db
from ..models.employee import EmployeeCreate, EmployeeResponse, EmployeeUpdate
from ..services.employee_service import EmployeeService

router = APIRouter(prefix="/employees", tags=["Employees"])
service = EmployeeService()
DatabaseSession = Annotated[Session, Depends(get_db)]


@router.post("/", response_model=EmployeeResponse, status_code=status.HTTP_201_CREATED)
def create_employee(employee: EmployeeCreate, db: DatabaseSession):
    try:
        return service.create_employee(db, employee)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.get("/", response_model=list[EmployeeResponse])
def get_all_employees(db: DatabaseSession):
    return service.get_all_employees(db)


@router.get("/{employee_id}", response_model=EmployeeResponse)
def get_employee(employee_id: int, db: DatabaseSession):
    try:
        return service.get_employee_by_id(db, employee_id)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


@router.put("/{employee_id}", response_model=EmployeeResponse)
def update_employee(employee_id: int, employee: EmployeeUpdate, db: DatabaseSession):
    try:
        return service.update_employee(db, employee_id, employee)
    except ValueError as exc:
        status_code = 404 if str(exc) == "Employee not found" else 400
        raise HTTPException(status_code=status_code, detail=str(exc)) from exc


@router.delete("/{employee_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_employee(employee_id: int, db: DatabaseSession):
    try:
        service.delete_employee(db, employee_id)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
