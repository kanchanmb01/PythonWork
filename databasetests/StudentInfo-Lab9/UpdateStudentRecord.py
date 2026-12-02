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

#Update single record frm Student table
#query="update Student set passingYear=%s where regNo=%s"
#values=("2016",3)

#cursor.execute(query,values)
#conn.commit()

print("--------------------------------------------------")

#Update multiple records
data = [
    ("2001",5),
    ("2001",6)
]

query="update Student set passingYear=%s where regNo=%s"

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