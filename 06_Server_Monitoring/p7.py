import psutil
memory = psutil.virtual_memory()
print("Total Memory",round(memory.total / (1024**3)),"GB")
print("Used Memory",round(memory.used / (1024**3)),"GB")
print("Available Memory",round(memory.available / (1024**3)),"GB")
print("Usage Percent",round(memory.percent),"%")
if memory.percent > 80:
    print("Warning: High Memory Usage")