import sqlite3 
conn = sqlite3.connect("broadridge.db")
cursor = conn.cursor()
cursor.execute("select * from students where id=1")
row = cursor.fetchone()
print(row)
print(row[1])
conn.close()