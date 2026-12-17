# with open("error.log","r") as file:
#     for line in file:
#         if "Error" in line:
#             print(line)

with open("error.log","r") as file:
    lines = file.readlines()[-1:]

for line in lines:
        print(line)