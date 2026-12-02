import os
import mysql.connector

conn=mysql.connector.connect(
    host="localhost", 
    user="root",
    password=os.environ["MYSQL_PASSWORD"],
    port=3306,
    database="test_db"
)

cursor=conn.cursor()
cursor.execute("show tables")

for db in cursor:
    print(db)

conn.close()