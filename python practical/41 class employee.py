class Employee:
    def __init__(self):
        self.name = ""
        self.department = ""
        self.salary = 0.0

    def read_info(self):
        self.name = input("Enter employee name: ")
        self.department = input("Enter department: ")
        self.salary = float(input("Enter salary: "))

    def print_info(self):
        print("Employee Name:", self.name)
        print("Department:", self.department)
        print("Salary:", self.salary)

# Test the class methods
emp = Employee()
emp.read_info()
print("\nEmployee Information:")
emp.print_info()
