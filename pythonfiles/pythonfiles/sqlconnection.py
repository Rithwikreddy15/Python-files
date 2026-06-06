import sqlite3;
import mysql.connector;

conn=mysql.connector.connect(host="mydbms.cipeuu4gmim5.us-east-1.rds.amazonaws.com",
                             user="admin",
                             password="Password#321",
                             database="mydbms");

# conn=sqlite3.connect('sqlcheck.db')

cursor=conn.cursor();



cursor.execute("create table demo(id int primary key, name varchar(100), age int)");

cursor.execute("insert into demo values(1, 'rithwik', 30),(2, 'nittesh',50)");

cursor.execute("update demo set age=100 where id=2");

# cursor.execute("select * from new");

conn.commit();

# rows=cursor.fetchall();
# for row in rows:
#     print(row)


