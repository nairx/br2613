class Employee:
    def __init__(self,name):
        self.name = name 
    def displayName(self):
        print(self.name)
    def displaySalary(self):
        print(1000)

class FullTimeEmployee(Employee):
    def __init__(self,name,salary):
        super().__init__(name)
        self.salary = salary
    def displaySalary(self):
        print(self.salary)

class PartTimeEmployee(Employee):
    def __init__(self,name,salary):
        super().__init__(name)
        self.salary = salary
    def displaySalary(self):
        print(self.salary+5000)