import sqlite3

conn = sqlite3.connect("broadridge.db")

cursor = conn.cursor()

cursor.execute("delete from students where id=1")

conn.commit()

conn.close()