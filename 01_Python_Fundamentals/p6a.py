# Employee Salary Calculator

# Employee Salary
 
emp_name = input("Enter Employee Name: ")
emp_id = input("Enter Employee id: ")
salary = int(input("Enter Basic Salary: "))
hra = int(input("Enter HRA: "))
da = int(input("Enter DA: "))
 
gross_salary = salary + hra + da
annual_salary = gross_salary * 12
 
# print(emp_name, gross_salary, annual_salary)

print("Employee name: ", emp_name)
print("Gross Salary: ", gross_salary)
print("Annual Salary: ", annual_salary)
 
 