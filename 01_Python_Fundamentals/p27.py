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

class Contractor(Employee):
     def __init__(self,name):
            super().__init__(name)


# e = FullTimeEmployee("John",1000)
# e.displayName()
# e.displaySalary()

# e1 = PartTimeEmployee("Cathy",3000)
# e1.displaySalary()
# e1.displaySalary()

e2 = Contractor("Mike")
e2.displaySalary()