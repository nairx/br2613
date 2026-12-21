# import psutil
# for process in psutil.process_iter(['pid','name','status']):
#     print(process.info)

import psutil
app_name = "Code.exe"
for process in psutil.process_iter(['pid','name','status']):
    if process.info["name"]== app_name and process.info["status"] == 'running':
        print(f"{app_name} is running")
        print(process.info)
        break 
else:
    print(f"{app_name} is not running")