# Name: Your Name | Roll No: 001 | Unit: 3 | Question: 3.2
# University Employee & Payroll System (Inheritance + Polymorphism)


class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print(f"[{self.emp_id}] {self.name} | {self.department} | "
              f"Type: {self.__class__.__name__}")


class FullTimeEmployee(Employee):
    HRA_RATE, DA_RATE, BONUS_RATE = 0.20, 0.10, 0.08

    def __init__(self, emp_id, name, department, base_salary):
        super().__init__(emp_id, name, department, base_salary)

    def calculate_salary(self):
        hra = self.base_salary * self.HRA_RATE
        da = self.base_salary * self.DA_RATE
        bonus = self.base_salary * self.BONUS_RATE
        return self.base_salary + hra + da + bonus


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked

    def display_info(self):
        super().display_info()
        print(f"    Rate: {self.hourly_rate}/hr × {self.hours_worked} hrs")


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, days_present, working_days=22):
        super().__init__(emp_id, name, department, stipend)
        self.days_present = days_present
        self.working_days = working_days

    def calculate_salary(self):
        attendance_factor = self.days_present / self.working_days
        return round(self.base_salary * attendance_factor, 2)

    def display_info(self):
        super().display_info()
        print(f"    Stipend: {self.base_salary} | Attendance: "
              f"{self.days_present}/{self.working_days} days")


def generate_payroll(employees):
    print("\n" + "=" * 70)
    print(f"{'MONTHLY PAYROLL REPORT':^70}")
    print("=" * 70)
    total = 0.0
    for emp in employees:              # polymorphism: same call, different behavior
        emp.display_info()
        pay = emp.calculate_salary()
        print(f"    Net Pay: {pay:,.2f}\n")
        total += pay
    print("-" * 70)
    print(f"Total Expenditure: {total:,.2f}")
    print("=" * 70)


if __name__ == "__main__":
    staff = [
        FullTimeEmployee(101, "Asha Verma", "Physics", 60000),
        FullTimeEmployee(102, "Rohit Sahu", "Computer Science", 75000),
        PartTimeEmployee(201, "Meera Das", "Library", 300, 80),
        PartTimeEmployee(202, "Karan Patel", "Canteen", 250, 96),
        Intern(301, "Ishaan Roy", "IT Cell", 8000, 20),
        Intern(302, "Priya Nair", "Research", 10000, 22),
    ]
    generate_payroll(staff)