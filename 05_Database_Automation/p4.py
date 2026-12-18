import sqlite3 
conn = sqlite3.connect("broadridge.db")
cursor = conn.cursor()
cursor.execute("select * from students")
rows = cursor.fetchall()
for row in rows:
    print(row)
conn.commit()
conn.close()