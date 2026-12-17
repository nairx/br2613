import csv 
import json 

json_data = '''
[
{"id":101,"name":"John"},
{"id":102,"name":"Cathy"},
{"id":103,"name":"Amy"}
]
'''

data = json.loads(json_data)
with open("output2.csv","w",newline="") as file:
    writer = csv.DictWriter(file,fieldnames=data[0].keys())
    writer.writeheader()
    writer.writerows(data)