import shutil
disk = shutil.disk_usage("C:\\")
total = round(disk.total / (1024 ** 3))
used = round(disk.used / (1024 ** 3))
free = round(disk.free / (1024 ** 3))
print(total,used,free)
usage = (used / total) * 100

if usage > 80:
    print("Warning: Disk space is running low")