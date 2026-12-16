from abc import ABC,abstractmethod

class Employee(ABC):
    def __init__(self,name):
        self.name = name 
    def displayName(self):
        print(self.name)
    @abstractmethod
    def displaySalary(self):
        pass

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


fullTimeEmployee = FullTimeEmployee("John",1000)
fullTimeEmployee.displaySalary()

partTimeEmployee = PartTimeEmployee("Mike",2000)
partTimeEmployee.displaySalary()