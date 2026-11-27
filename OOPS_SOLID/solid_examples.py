from abc import ABC, abstractmethod
from typing import Protocol


# SRP: employee data, persistence, reports, and notifications are separate.
class Employee:
    def __init__(self, name: str, salary: float):
        self.name = name
        self.salary = salary


class EmployeeRepository:
    def save(self, employee: Employee) -> None:
        print(f"Saving {employee.name}")


class SalaryReport:
    def generate(self, employee: Employee) -> str:
        return f"Salary report for {employee.name}: {employee.salary}"


class EmailService:
    def send(self, employee: Employee) -> None:
        print(f"Sending email to {employee.name}")


# OCP and DIP: processor depends on a small payment contract.
class PaymentMethod(ABC):
    @abstractmethod
    def pay(self, amount: float) -> None:
        raise NotImplementedError


class UPIPayment(PaymentMethod):
    def pay(self, amount: float) -> None:
        print(f"UPI payment successful: {amount}")


class CardPayment(PaymentMethod):
    def pay(self, amount: float) -> None:
        print(f"Card payment successful: {amount}")


class PaymentProcessor:
    def process(self, payment_method: PaymentMethod, amount: float) -> None:
        payment_method.pay(amount)


# LSP: only flying birds expose fly(); penguins do not promise that behavior.
class Bird:
    def eat(self) -> None:
        print("Bird is eating")


class FlyingBird(Bird):
    def fly(self) -> None:
        print("Bird is flying")


class Sparrow(FlyingBird):
    pass


class Penguin(Bird):
    def swim(self) -> None:
        print("Penguin is swimming")


# ISP: implementations opt into only the capabilities they support.
class Printer(Protocol):
    def print_document(self, document: str) -> None: ...


class Scanner(Protocol):
    def scan_document(self) -> str: ...


class BasicPrinter:
    def print_document(self, document: str) -> None:
        print(f"Printing: {document}")


class MultiFunctionPrinter:
    def print_document(self, document: str) -> None:
        print(f"Printing: {document}")

    def scan_document(self) -> str:
        return "Scanned document"


# OrderService receives focused collaborators (DIP + SRP).
class InventoryService:
    def check_stock(self, product: dict, quantity: int) -> bool:
        return product["stock"] >= quantity

    def reduce_stock(self, product: dict, quantity: int) -> None:
        product["stock"] -= quantity


class OrderRepository(ABC):
    @abstractmethod
    def save(self, order: dict) -> None:
        raise NotImplementedError


class InMemoryOrderRepository(OrderRepository):
    def save(self, order: dict) -> None:
        print("Order saved", order)


class OrderService:
    def __init__(self, payment: PaymentMethod, inventory: InventoryService,
                 repository: OrderRepository):
        self.payment = payment
        self.inventory = inventory
        self.repository = repository

    def create_order(self, customer: str, product: dict, quantity: int) -> str:
        if not self.inventory.check_stock(product, quantity):
            return "Insufficient stock"
        amount = product["price"] * quantity
        self.payment.pay(amount)
        self.inventory.reduce_stock(product, quantity)
        self.repository.save({
            "customer": customer,
            "product": product["name"],
            "quantity": quantity,
            "amount": amount,
        })
        return "Order placed successfully"


if __name__ == "__main__":
    product = {"name": "Laptop", "price": 50000, "stock": 10}
    order_service = OrderService(UPIPayment(), InventoryService(), InMemoryOrderRepository())
    print(order_service.create_order("Irfan", product, 2))
