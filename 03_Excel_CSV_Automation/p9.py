from openpyxl import load_workbook

workbook = load_workbook("emp1.xlsx")

sheet = workbook.active

# sheet["B1"] = "Employee Name"

sheet.cell(row=2,column=4).value = 90000


workbook.save("emp1.xlsx")