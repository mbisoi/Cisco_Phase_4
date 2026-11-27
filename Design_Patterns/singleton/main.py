from fastapi import FastAPI

app = FastAPI(title="Singleton Pattern Demo")


class DatabaseConnection:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.connection = "Database connection successful"
            print("Database manager created")
        return cls._instance

    def get_connection(self) -> str:
        return self.connection


@app.get("/employees")
def get_employees():
    database = DatabaseConnection()
    return {"service": "Employee Service", "connection": database.get_connection(),
            "object_id": id(database)}


@app.get("/departments")
def get_departments():
    database = DatabaseConnection()
    return {"service": "Department Service", "connection": database.get_connection(),
            "object_id": id(database)}
