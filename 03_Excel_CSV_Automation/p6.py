# from openpyxl import load_workbook
# workbook = load_workbook("emp.xlsx")
# sheet = workbook.active
# for row in sheet.iter_rows(values_only=True):
#     print(row)

# from openpyxl import load_workbook
# workbook = load_workbook("emp.xlsx")
# sheet = workbook["Salary"]
# for row in sheet.iter_rows(values_only=True):
#     print(row)

# from openpyxl import load_workbook
# workbook = load_workbook("emp.xlsx")
# sheet = workbook.worksheets[0]
# for row in sheet.iter_rows(values_only=True):
#     print(row)

# from openpyxl import load_workbook
# workbook = load_workbook("emp.xlsx")
# for sheet in workbook.worksheets:
#     print("Sheet:",sheet.title)
#     for row in sheet.iter_rows(values_only=True):
#         print(row)

from openpyxl import load_workbook
workbook = load_workbook("emp.xlsx")
# print(workbook.sheetnames)
sheet = workbook["Employees"]
# print(sheet["A1"].value)
for row in sheet.iter_rows(min_row=1,max_row=2,min_col=1,max_col=2,values_only=True):
    print(row)