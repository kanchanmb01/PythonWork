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

#IN paramter-regNo and OUT parameter-Student name
args=(6,None)

#call procedure
result_args=cursor.callproc("sp_getByRegNo",args)

print("Student name:",result_args[1])

cursor.close()
conn.close()
