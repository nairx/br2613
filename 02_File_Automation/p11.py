# from glob import glob 
# # files = glob("01_Python_Fundamentals/*.py")
# files = glob("*.py")
# print(files)

# from pathlib import Path 
# # folder = Path("01_Python_Fundamentals")
# folder = Path(".")
# for file in folder.glob("*.py"):
#     print(file)

# from pathlib import Path 
# folder = Path(".")
# for file in folder.rglob("*.py"):
#     print(file)

from pathlib import Path 
folder = Path("01_Python_Fundamentals")
for file in folder.rglob("*.py"):
    with open(file,"r") as f:
        data = f.read()
        if "Error" in data:
            print(file)