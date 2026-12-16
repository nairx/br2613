from parent import Employee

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