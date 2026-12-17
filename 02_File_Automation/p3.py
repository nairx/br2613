# import os 
# if os.path.exists("reports"): #or filename
#     print("Exists")
# else:
#     print("Does not exist")

# import os 
# if os.path.isfile("requirements.txt"):
#     print("Is a file")
# else:
#     print("Not a file")


import os 
if os.path.isdir("reports"):
    print("Is a folder")
else:
    print("Not a folder")