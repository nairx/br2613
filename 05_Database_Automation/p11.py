# import mysql.connector
# import os
# from dotenv import load_dotenv
# load_dotenv()
# conn = mysql.connector.connect(
#     host="localhost",
#     user=os.getenv("DB_USER"),
#     password=os.getenv("DB_PASSWORD")
# )
# cursor = conn.cursor()
# cursor.execute("create database broadridge")
# conn.commit()
# conn.close()


import mysql.connector
import os
from dotenv import load_dotenv
load_dotenv()
conn = mysql.connector.connect(
    host="localhost",
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    database="broadridge"
)
cursor = conn.cursor()
cursor.execute("create table students (name varchar(100),age int)")
conn.commit()
conn.close()