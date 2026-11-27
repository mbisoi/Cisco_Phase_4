from abc import ABC, abstractmethod


class Employee(ABC):
    def __init__(self, name: str, salary: float):
        self.name = name
        self.salary = salary

    @abstractmethod
    def calculate_bonus(self) -> float:
        raise NotImplementedError

    def display_details(self) -> None:
        print(f"Name: {self.name}")
        print(f"Salary: {self.salary}")


class Developer(Employee):
    def __init__(self, name: str, salary: float, technology: str):
        super().__init__(name, salary)
        self.technology = technology

    def calculate_bonus(self) -> float:
        return self.salary * 0.20


class Manager(Employee):
    def calculate_bonus(self) -> float:
        return self.salary * 0.30


class Tester(Employee):
    def calculate_bonus(self) -> float:
        return self.salary * 0.15


class Payment(ABC):
    @abstractmethod
    def process_payment(self, amount: float) -> None:
        raise NotImplementedError


class CreditCardPayment(Payment):
    def process_payment(self, amount: float) -> None:
        print(f"Processing credit card payment: {amount}")


class UPIPayment(Payment):
    def process_payment(self, amount: float) -> None:
        print(f"Processing UPI payment: {amount}")


if __name__ == "__main__":
    employees: list[Employee] = [
        Developer("Irfan", 80000, "Python"),
        Manager("Rahul", 100000),
        Tester("Amit", 60000),
    ]
    for employee in employees:
        employee.display_details()
        print("Bonus:", employee.calculate_bonus())
        print("------------------")

    for payment in (CreditCardPayment(), UPIPayment()):
        payment.process_payment(5000)
