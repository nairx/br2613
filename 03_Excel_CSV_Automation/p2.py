# import csv 
# data = [
#     ["Name","Age"],
#     ["John",21],
#     ["Amy",23]
# ]
# with open("output.csv",'w',newline="") as file:
#     writer =  csv.writer(file)
#     writer.writerows(data)


import csv 
data = [
    ["Brian",21],
    ["Chastity",23]
]
with open("output.csv",'a',newline="") as file:
    writer =  csv.writer(file)
    writer.writerows(data)
