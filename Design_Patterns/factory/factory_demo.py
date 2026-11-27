from abc import ABC, abstractmethod


class EmployeeRepository(ABC):
    @abstractmethod
    def get_employees(self) -> list[dict]:
        raise NotImplementedError


class SQLiteRepository(EmployeeRepository):
    def get_employees(self) -> list[dict]:
        return [
            {"id": 101, "name": "Rahul", "db": "SQLite"},
            {"id": 102, "name": "Amit", "db": "SQLite"},
        ]


class MySQLRepository(EmployeeRepository):
    def get_employees(self) -> list[dict]:
        return [
            {"id": 201, "name": "John", "db": "MySQL"},
            {"id": 202, "name": "David", "db": "MySQL"},
        ]


class MongoDBRepository(EmployeeRepository):
    def get_employees(self) -> list[dict]:
        return [
            {"id": 301, "name": "Neha", "db": "MongoDB"},
            {"id": 302, "name": "Priya", "db": "MongoDB"},
        ]


class RepositoryFactory:
    @staticmethod
    def create_repository(db_type: str) -> EmployeeRepository:
        repositories = {
            "sqlite": SQLiteRepository,
            "mysql": MySQLRepository,
            "mongodb": MongoDBRepository,
        }
        try:
            return repositories[db_type.lower()]()
        except KeyError:
            raise ValueError("Unsupported database") from None


class EmployeeService:
    def __init__(self, repository: EmployeeRepository):
        self.repository = repository

    def get_employees(self) -> list[dict]:
        return self.repository.get_employees()


if __name__ == "__main__":
    database_type = input("Enter database type (sqlite/mysql/mongodb): ")
    service = EmployeeService(RepositoryFactory.create_repository(database_type))
    print(service.get_employees())
