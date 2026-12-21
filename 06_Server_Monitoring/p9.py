# import shutil

# disk = shutil.disk_usage("C:\\")
# total = round(disk.total / (1024 ** 3))
# used = round(disk.used / (1024 ** 3))
# free = round(disk.free / (1024 ** 3))
# print(total,used,free)
# usage = (used / total) * 100
# if usage > 80:
#     print("Warning: Disk space is running low")


import psutil
from time import sleep
from datetime import datetime
while True:
    disk = psutil.disk_usage("C:\\")
    usage = disk.percent
    if usage > 80:
        with open("healthcheck.log","a") as file:
            dt = datetime.now()
            file.write(f"Alert-{dt}-{usage}\n")
    sleep(2)

