# Unit: 3
# Question: 3.2 - University Employee & Payroll System

class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print(f"{self.emp_id:<6}{self.name:<16}{self.department:<10}"
              f"{type(self).__name__:<18}{self.calculate_salary():>12.2f}")


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.bonus = bonus

    def calculate_salary(self):
        hra = 0.20 * self.base_salary
        da = 0.10 * self.base_salary
        return self.base_salary + hra + da + self.bonus


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate = hourly_rate
        self.hours = hours

    def calculate_salary(self):
        return self.hourly_rate * self.hours


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, days_present, working_days=26):
        super().__init__(emp_id, name, department, stipend)
        self.attendance = days_present / working_days

    def calculate_salary(self):
        return self.base_salary * self.attendance


employees = [
    FullTimeEmployee("E01", "Asha Verma", "CSE", 50000, 5000),
    FullTimeEmployee("E02", "Rohit Sahu", "ECE", 45000, 3000),
    PartTimeEmployee("E03", "Neha Singh", "Maths", 600, 48),
    Intern("E04", "Aman Das", "CSE", 12000, 24),
    Intern("E05", "Priya Nair", "Library", 10000, 26),
]

print("MONTHLY PAYROLL REPORT")
print(f"{'ID':<6}{'Name':<16}{'Dept':<10}{'Type':<18}{'Salary':>12}")
print("-" * 62)
for employee in employees:
    employee.display_info()  # polymorphism: each class computes its own pay
print("-" * 62)
total = sum(e.calculate_salary() for e in employees)
print(f"{'Total expenditure':<50}{total:>12.2f}")
