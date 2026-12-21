import sqlite3
import pandas as pd
conn = sqlite3.connect("broadridge.db")

df =  pd.read_sql_query("select * from students",conn)

print(df)

conn.close()

