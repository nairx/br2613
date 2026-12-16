def enterEmployeeDetails():
    emp_name = input("Enter Employee Name : ")
    basic_salary = int(input("Enter Basic Salary : "))
    hra = int(input("Enter HRA : "))
    other_allowance = int(input("Enter Other Allowance : "))    
    return (emp_name, basic_salary, hra, other_allowance)
 
def calculateGrossSalary(basic_salary,hra,other_allowance):
 
    gross_salary = basic_salary + hra + other_allowance
    return gross_salary
 
def calculateTax(grossSalary):
    tax = grossSalary * 0.10
    return tax
 
def displaySalarySlip(emp_name, basic_salary, hra, other_allowance, gross_salary, tax):
 
    net_salary = gross_salary - tax
 
    print("\n===== EMPLOYEE SALARY SLIP =====")
    print("Employee Name:", emp_name)
    print("Basic Salary:", basic_salary)
    print("HRA:", hra)
    print("Other Allowance:", other_allowance)
 
    print("--" * 20)
 
    print("Gross Salary:", gross_salary)
    print("Tax:", tax)
    print("Net Salary:", net_salary)
 
emp_name = ""
basic_salary = 0
hra = 0
other_allowance = 0
gross_salary = 0
tax = 0
details_entered = False
gross_calculated = False
tax_calculated = False
 
while True:
    print("\n===== EMPLOYEE PAYROLL SYSTEM =====")
    print("1. Enter Employee Details")
    print("2. Calculate Gross Salary")
    print("3. Calculate Tax")
    print("4. Display Salary Slip")
    print("5. Exit")
 
    option = input("Select option : ")
 
    if option == "1":
 
        emp_name, basic_salary, hra, other_allowance = enterEmployeeDetails()
        print("Employee Details saved Successfully")
 
        details_entered = True
        gross_calculated = False
        tax_calculated = False
 
    elif option == "2":
 
        if details_entered:
            gross_salary = calculateGrossSalary(
                basic_salary, hra, other_allowance
            )
            gross_calculated = True
            print("Gross Salary:", gross_salary)
 
        else:
            print("Please enter employee details first!")
 
    elif option == "3":
 
        if gross_calculated:
            tax = calculateTax(gross_salary)
            tax_calculated = True
            print("Tax Amount:", tax)
 
        else:
            print("Please calculate gross salary first!")
 
    elif option == "4":
 
        if tax_calculated:
            displaySalarySlip(
                emp_name, basic_salary, hra, other_allowance, gross_salary, tax
            )
 
        else:
            print("Please calculate tax first!")
 
    elif option == "5":
 
        print("Thank you for using Employee Payroll System!")
        break
 
    else:
        print("Invalid option. Please try again.")
 
 