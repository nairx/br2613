class Employee:
    def __init__(self,name):
        self.name = name 
    def displayName(self):
        print(self.name)

class FullTimeEmployee(Employee):
    def __init__(self,name,salary):
        super().__init__(name)
        self.salary = salary
    def displaySalary(self):
        print(self.salary)

class PartTimeEmployee(Employee):
    def __init__(self,name,incentive):
        super().__init__(name)
        self.incentive = incentive
    def displayIncentive(self):
        print(self.incentive)
        

e = FullTimeEmployee("John",1000)
e.displayName()
e.displaySalary()

e1 = PartTimeEmployee("Cathy",3000)
e1.displayName()
e1.displayIncentive()