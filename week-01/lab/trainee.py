from oop_salaries import Employee, SalaryPrinter


class TraineeEmployee(Employee):
    HOURLY_RATE = 10

    def calculate_salary(self) -> int:
        return self.hours * self.HOURLY_RATE


SalaryPrinter().print_salaries([TraineeEmployee("Lina", 100)])
