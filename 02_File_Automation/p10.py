# from pathlib import Path 
# file = Path("report.txt")
# file.write_text("Sales Report")

from pathlib import Path 
file = Path("report.txt")
data = file.read_text()
print(data)

