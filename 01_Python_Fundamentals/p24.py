# class Employee:
#     def display(self):
#         print("John")

# e = Employee()
# e.display()


# class Employee:
#     def __init__(self,name):
#         self.name = name
#     def display(self):
#         print(self.name)

# e = Employee("John")
# e.display()
# e1 = Employee("Amy")
# e1.display()


# class Employee:
#     def __init__(self,name,salary):
#         self.name = name
#         self.salary = salary
#     def displayName(self):
#         print(self.name)
#     def displaySalary(self):
#         print(self.salary)

# e = Employee("John",10000)
# e.displayName()
# e.displaySalary()


class BankAccount:
    pass


account = BankAccount("John",5000)
account.viewBalance()