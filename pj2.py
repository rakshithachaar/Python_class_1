import mysql.connector

conn=mysql.connector.connect(
    host="localhost",
    port="3306",
    user="root",
    password="tiger",
    database="lap"
)
cursor=conn.cursor()

id=int(input("Enter your id:"))
name=input("Enter food name:")
rest_name=input("Enter your restaurant name:")

query2="insert into items(id,name,rname) values(%s,%s,%s)"
value=(id,name,rest_name)
cursor.execute(query2,value)
print("data inserted successfully")

conn.commit()

cursor.close()
conn.close()
