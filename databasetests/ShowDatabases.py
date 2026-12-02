import os
import mysql.connector

conn=mysql.connector.connect(
    host="localhost", #working for 127.0.0.1 as well
    user="root",
    password=os.environ["MYSQL_PASSWORD"],
    port=3306
)

cursor=conn.cursor()
cursor.execute("show databases")

for db in cursor:
    print(db)

conn.close()