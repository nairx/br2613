import sqlite3
import pandas as pd
conn = sqlite3.connect("broadridge.db")
data = {
    "name":["Nick","Chastity"],
    "age":[21,25]
}
df = pd.DataFrame(data)
df.to_sql("students",conn,if_exists="append",index=False)
conn.close()