from openpyxl import Workbook
workbook = Workbook()
sheet1 = workbook.active
sheet1.title = "Employees"
sheet2 = workbook.create_sheet("Sales")
sheet3 = workbook.create_sheet("Expenses")

sheet1.append(["ID","Name","Department"])
sheet1.append([101,"John","IT"])
sheet1.append([102,"Cathy","IT"])
sheet1.append([103,"Amy","HR"])

sheet2.append(["Product","Sales"])
sheet2.append((["Laptop",50000]))

sheet3.append(["Category","Amount"])
sheet3.append(["Travel",10000])

workbook.save("company_report.xlsx")
