# class csv:
#     def __init__(self,file,fieldnames):
#         pass
#     def writerheader(self):
#         #write the fieldnames as first line
#         pass
#     def writerow(self,data):
#         pass

import csv 
# from csv import DictWriter
data = {
    "EmployeeID":101,
    "Name":"John"
}
with open("output1.csv","w",newline="") as file:
    writer = csv.DictWriter(file,fieldnames=data.keys())
    writer.writeheader()
    writer.writerow(data)