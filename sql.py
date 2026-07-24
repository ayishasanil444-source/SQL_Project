import pymysql

conn = pymysql.connect(
    host="localhost",
    user="root",
    password="ayisha1244",
    database="luminar"
)

cur = conn.cursor()

# sql = "CREATE TABLE student(id INT PRIMARY KEY, name VARCHAR(20))
# sql = "CREATE TABLE Course(id INT PRIMARY KEY, name VARCHAR(20))"
# sql="insert into student values(1,'Ayisha')"
# sql="insert into student values(2,'Mickey')"
# sql="insert into student values(3,'Tom')"
# sql="insert into student values(4,'Jerry')"
# sql="insert into student values(5,'Minnie')"
sql="Select * from student"
cur.execute(sql)

rows=cur.fetchone() #one row
print(rows)

# rows=cur.fetchall() #all rows
# rows=cur.fetchmany()
# print(rows[0],rows[1],rows[2],rows[3],rows[4])
# for i in rows:
#     # print(i)
#     print(i[0],i[1])
conn.commit()
conn.close()