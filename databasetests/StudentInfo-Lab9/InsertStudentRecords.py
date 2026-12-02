import os
import mysql.connector

conn=mysql.connector.connect(
    host="localhost", #working for 127.0.0.1 as well
    user="root",
    password=os.environ["MYSQL_PASSWORD"],
    port=3306,
    database="stud_info"
)

cursor=conn.cursor()


#Insert one record
#query= "insert into Student(name,gender,degree,passingYear) values (%s,%s,%s,%s)"
#values = ("Student1","F","Bachelor Of Engineering","2025")
#cursor.execute(query,values)
#conn.commit()

#Insert many records

query= "insert into Student(name,gender,degree,passingYear) values (%s,%s,%s,%s)"
values=[
    ("Student2","M","Bsc","2021"),
    ("Student3","F","Bcom","2022"),
    ("Student4","F","Mcs","2023"),
    ("Student4","M","BBA","2024")
]
cursor.executemany(query,values)
conn.commit()

conn.close()