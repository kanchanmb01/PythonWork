import os
import mysql.connector

conn= mysql.connector.connect(
    host="localhost",
    port=3306,
    user="root",
    password=os.environ["MYSQL_PASSWORD"],
    database="stud_info"
)

cursor=conn.cursor()

#Delete single record from user table
#query="Delete from Student where regNo=%s"
#value=(1,)

#cursor.execute(query,value)
#conn.commit()

print("--------------------------------------------------")

#Update multiple records
data = [
    (2,),(3,)
]

query="Delete from Student where regNo=%s"

cursor.executemany(query,data)

conn.commit()

print("--------------------------------------------------")


conn.close()