from fastapi import FastAPI, HTTPException

app = FastAPI(title="Employee Service")
employees = {
    101: {"id": 101, "name": "Irfan", "department_id": 10, "salary": 50000},
    102: {"id": 102, "name": "Rahul", "department_id": 20, "salary": 60000},
}


@app.get("/")
def home():
    return {"message": "Employee Service Running"}


@app.get("/employees/{employee_id}")
def get_employee(employee_id: int):
    employee = employees.get(employee_id)
    if employee is None:
        raise HTTPException(status_code=404, detail="Employee not found")
    return employee


@app.get("/employees")
def get_all_employees():
    return list(employees.values())
