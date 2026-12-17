import shutil 

# shutil.copy("requirements.txt","backup_requirements.txt")

# shutil.copy("requirements.txt","backup/requirements.txt")

shutil.move("requirements.txt","backup/requirements.txt")