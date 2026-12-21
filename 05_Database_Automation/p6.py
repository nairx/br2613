import sqlite3 
conn = sqlite3.connect("broadridge.db")
cursor = conn.cursor()
sql = '''
update students
set age=32
where id=1
'''
cursor.execute(sql)
conn.commit()
conn.close()