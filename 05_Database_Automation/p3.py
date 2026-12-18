import sqlite3 
conn = sqlite3.connect("broadridge.db")
cursor = conn.cursor()
data = [
    ("Mike",23),
    ("Cathy",24),
    ("Amy",25)
]
sql = '''
insert into students(name,age)
values(?,?)
'''
cursor.executemany(sql,data)
conn.commit()
conn.close()