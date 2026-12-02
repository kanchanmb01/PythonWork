import os
import mysql.connector

conn= mysql.connector.connect(
    host="localhost",
    port=3306,
    user="root",
    password=os.environ["MYSQL_PASSWORD"],
    database="stud_info"
)

cursor= conn.cursor()

query="select * from Student"
cursor.execute(query)
records = cursor.fetchall()
print(records)

conn.close()