# file = open("students.txt","w")
# file.write("John\n")
# file.write("Amy\n")
# file.write("Mike\n")
# file.close()

# with open("students.txt","w") as file:
#     file.write("John\n")
#     file.write("Amy\n")
#     file.write("Mike\n")

# with open("students.txt","a") as file:
#     file.write("Cathy\n")
#     file.write("Brian\n")

# with open("students.txt","r") as file:
#     data = file.read()

# print(data)


with open("students.txt","r") as file:
    for line in file:
        print(line)
