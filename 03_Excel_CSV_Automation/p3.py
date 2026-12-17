import csv 

data = {
    "EmployeeID":101,
    "Name":"John"
}

with open("output1.csv","w",newline="") as file:
    writer = csv.DictWriter(file,fieldnames=data.keys())
    writer.writeheader()
    writer.writerow(data)