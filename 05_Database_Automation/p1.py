import sqlite3 
conn = sqlite3.connect("broadridge.db")
cursor = conn.cursor()
sql = '''
create table if not exists students(
id integer primary key autoincrement,
name text not null,
age integer
)
'''
cursor.execute(sql)
conn.commit()
conn.close()