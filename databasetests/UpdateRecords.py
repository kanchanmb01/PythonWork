import os
import mysql.connector

conn= mysql.connector.connect(
    host="localhost",
    port=3306,
    user="root",
    password=os.environ["MYSQL_PASSWORD"],
    database="test_db"
)

cursor=conn.cursor()

#Update single record frm user table
#query="update users set emailid=%s where id=%s"
#values=("xyz4@gmail.com",3)

#cursor.execute(query,values)
#conn.commit()

print("--------------------------------------------------")

#Update multiple records
data = [
    ("Sachi1",4),
    ("Nyaya1",5)
]

query="update users set name=%s where id=%s"

for val in data:
    cursor.execute(query,val)

conn.commit()

print("--------------------------------------------------")

rec_updated=cursor.rowcount

if rec_updated:
    print("Records updated Successfully")
else:
    print("Record updation failed")

conn.close()