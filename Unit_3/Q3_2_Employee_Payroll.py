# Unit: 3 | Question: 3.2
# Employee payroll using inheritance and polymorphism

class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = float(base_salary)

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print(f"{self.emp_id:<8} {self.name:<15} {self.department:<15} "
              f"₹{self.calculate_salary():,.2f}")

class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra, da, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra, self.da, self.bonus = hra, da, bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus

class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked

class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_factor):
        super().__init__(emp_id, name, department, 0)
        self.stipend = stipend
        self.attendance_factor = attendance_factor

    def calculate_salary(self):
        return self.stipend * self.attendance_factor

employees = []

def read_float(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value < 0:
                print("Value cannot be negative.")
                continue
            return value
        except ValueError:
            print("Enter a valid number.")

while True:
    print("\\n1 Add full-time employee")
    print("2 Add part-time employee")
    print("3 Add intern")
    print("4 Generate payroll report")
    print("0 Exit")
    choice = input("Choice: ").strip()

    if choice == "0":
        break
    elif choice in {"1", "2", "3"}:
        emp_id = input("Employee ID: ")
        name = input("Name: ")
        department = input("Department: ")
        if choice == "1":
            base = read_float("Base salary: ")
            hra = read_float("HRA: ")
            da = read_float("DA: ")
            bonus = read_float("Bonus: ")
            employees.append(FullTimeEmployee(emp_id, name, department, base, hra, da, bonus))
        elif choice == "2":
            rate = read_float("Hourly rate: ")
            hours = read_float("Hours worked: ")
            employees.append(PartTimeEmployee(emp_id, name, department, rate, hours))
        else:
            stipend = read_float("Fixed stipend: ")
            factor = read_float("Attendance factor (0 to 1): ")
            if factor > 1:
                print("Attendance factor must be between 0 and 1.")
                continue
            employees.append(Intern(emp_id, name, department, stipend, factor))
        print("Employee added.")
    elif choice == "4":
        print("\\nMONTHLY PAYROLL REPORT")
        print(f"{'ID':<8} {'Name':<15} {'Department':<15} Salary")
        print("-" * 60)
        total = 0
        for employee in employees:
            employee.display_info()
            total += employee.calculate_salary()
        print("-" * 60)
        print(f"Total employees: {len(employees)}")
        print(f"Total expenditure: ₹{total:,.2f}")
    else:
        print("Invalid choice.")
