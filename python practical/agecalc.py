class Student:
    def __init__(self):
        self.name=input("enter you name")
        self.roll=int(input("enter your roll"))
        self.b_date=int(input("enter birth date"))
        self.b_mon=input("enter birth month")
        self.b_year=int(input("enter birth year"))
    def calculate_age(self):
        age=2024-self.b_year
        print("your age is",age,"years")
obj=Student()
obj.calculate_age()
