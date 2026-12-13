from abc import ABC, abstractmethod


class Employee(ABC):
    """Base class: holds employee data and defines the salary contract."""

    def __init__(self, name: str, hours: int):
        self.name = name
        self.hours = hours

    @abstractmethod
    def calculate_salary(self) -> int:
        """Return the salary without printing it."""


class FullTimeEmployee(Employee):
    HOURLY_RATE = 25
    FIXED_BONUS = 500

    def calculate_salary(self) -> int:
        return self.hours * self.HOURLY_RATE + self.FIXED_BONUS


class PartTimeEmployee(Employee):
    HOURLY_RATE = 20

    def calculate_salary(self) -> int:
        return self.hours * self.HOURLY_RATE


class SalaryPrinter:
    """Only responsible for output."""

    def print_salaries(self, employees: list[Employee]) -> None:
        for employee in employees:
            print(employee.name, employee.calculate_salary())


def main() -> None:
    employees = [
        FullTimeEmployee("Ahmad", 160),
        PartTimeEmployee("Sarah", 80),
        FullTimeEmployee("Omar", 150),
    ]
    SalaryPrinter().print_salaries(employees)


if __name__ == "__main__":
    main()
