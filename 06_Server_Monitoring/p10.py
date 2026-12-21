import os 
for root, dirs, files in os.walk("backup"):
    print(root)
    print(dirs)
    print(files)
    print("-----------------")