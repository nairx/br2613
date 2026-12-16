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
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance
 
    def viewBalance(self):
        print(f"Account Holder: {self.name}")
        print(f"Account Balance: {self. balance}")

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be greater than zero.")
        else:
            self.balance += amount
            print("Deposit successful.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be greater than zero.")
        elif amount > self.balance:
            print("Insufficient balance.")
        else:
            self.balance -= amount
            print("Withdrawal successful.")


account = BankAccount("John",5000)
account.viewBalance()
account.deposit(1000)
account.viewBalance()
account.withdraw(500)
account.viewBalance()