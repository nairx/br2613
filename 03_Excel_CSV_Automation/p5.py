from openpyxl import Workbook
workbook = Workbook()
sheet = workbook.active
sheet.title = "Employees"
sheet.append(["ID","Name"])
sheet.append([101,"John"])
sheet.append([102,"Amy"])
sheet.append([103,"Cathy"])
workbook.save("emp.xlsx")