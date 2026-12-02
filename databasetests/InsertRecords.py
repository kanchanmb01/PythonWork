import os
import mysql.connector

conn=mysql.connector.connect(
    host="localhost", #working for 127.0.0.1 as well
    user="root",
    password=os.environ["MYSQL_PASSWORD"],
    port=3306,
    database="test_db"
)

cursor=conn.cursor()

#Insert one record
#query= "insert into users(name,emailid) values (%s,%s)"
#values = ("user1","user1@gmail.com")
#cursor.execute(query,values)
#conn.commit()

#Insert many records
query="insert into users(name,emailid) values(%s,%s)"
values=[
    ("user2","user2@gmail.com"),
    ("user3","user3@gmail.com"),
    ("user4","user4@gmail.com")
]
cursor.executemany(query,values)
conn.commit()

conn.close()