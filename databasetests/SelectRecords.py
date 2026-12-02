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

#Select all records from users table
query="select * from users"
cursor.execute(query)
records=cursor.fetchall()
for row in records:
   print(row)

print("--------------------------------------------------")

#Fetch specific records
query="select * from users where id=%s"
values=(2,)
cursor.execute(query,values)
record = cursor.fetchone()
print(record)

print("--------------------------------------------------")

#Fetch number of records with given condition
query="select * from users where name=%s"
values=("user2",)
cursor.execute(query,values)
records = cursor.fetchall()
print(records)

print("--------------------------------------------------")

#Fetch count of records
print("All records count in a table:")
query ="select count(*) from users"
cursor.execute(query)
record = cursor.fetchone()
print(record)

print("--------------------------------------------------")

print("All records count in a table with email id NOT NULL:")
query="select count(emailid) from users"
cursor.execute(query)
record=cursor.fetchone()
print(record)

print("--------------------------------------------------")

conn.close()