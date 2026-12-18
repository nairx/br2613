import pandas as pd
data = {
  "Name": ["Rahul", "Anita", "John", "Meena","Ron"],
  "Department": ["IT", "HR", "Finance", "IT","IT"],
  "Salary": [50000, 45000, 60000, 55000,90000]
}
df = pd.DataFrame(data)
# df = df[df["Department"] == "IT"]
df = df[df["Salary"] > 50000]
df = df.sort_values(by="Salary",ascending=False)
# print(df)
df.to_excel("EmployeeSalaryDetails.xlsx",index=False)
