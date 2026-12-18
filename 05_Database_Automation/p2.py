import sqlite3 
conn = sqlite3.connect("broadridge.db")
cursor = conn.cursor()
sql = '''
insert into students(name,age)
values(?,?)
'''
cursor.execute(sql,("John",21))
conn.commit()
conn.close()