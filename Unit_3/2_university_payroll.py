# Name: Surya Pratap Singh
# Roll No: RU_25-10758
# Unit: 3
# Question No: 3.2
# Title: University Employee & Payroll System


class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        return f"{self.emp_id:<6}{self.name:<20}{self.department:<14}{'Employee':<14}"


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra_pct, da_pct, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra_pct = hra_pct
        self.da_pct = da_pct
        self.bonus = bonus

    def calculate_salary(self):
        hra = self.base_salary * self.hra_pct / 100
        da = self.base_salary * self.da_pct / 100
        return self.base_salary + hra + da + self.bonus

    def display_info(self):
        return f"{self.emp_id:<6}{self.name:<20}{self.department:<14}{'Full-Time':<14}"


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked

    def display_info(self):
        return f"{self.emp_id:<6}{self.name:<20}{self.department:<14}{'Part-Time':<14}"


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_pct):
        super().__init__(emp_id, name, department, stipend)
        self.attendance_pct = attendance_pct

    def calculate_salary(self):
        return self.base_salary * self.attendance_pct / 100

    def display_info(self):
        return f"{self.emp_id:<6}{self.name:<20}{self.department:<14}{'Intern':<14}"


staff = [
    FullTimeEmployee(101, "Dr. Ramesh Verma", "Physics", 60000, 20, 10, 5000),
    FullTimeEmployee(102, "Prof. Anita Singh", "Computer Sc.", 75000, 20, 10, 8000),
    PartTimeEmployee(201, "Mohit Sharma", "Maths", 500, 80),
    PartTimeEmployee(202, "Kavita Yadav", "English", 450, 64),
    Intern(301, "Rahul Kumar", "Computer Sc.", 10000, 90),
    Intern(302, "Neha Gupta", "Physics", 12000, 75),
]

print("=" * 68)
print("       UNIVERSITY MONTHLY PAYROLL REPORT")
print("=" * 68)
print(f"{'ID':<6}{'Name':<20}{'Department':<14}{'Type':<14}{'Salary (Rs.)':>12}")
print("-" * 68)

total = 0
for emp in staff:                           # polymorphism: same call, different behaviour
    salary = emp.calculate_salary()
    total += salary
    print(f"{emp.display_info()}{salary:>12,.2f}")

print("-" * 68)
print(f"{'TOTAL MONTHLY EXPENDITURE':<54}{total:>12,.2f}")
print("=" * 68)
