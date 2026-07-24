import pymysql

conn = pymysql.connect(
    host="localhost",
    user="root",
    password="ayisha1244",
    database="luminar"
)

cur = conn.cursor()

# sql = "CREATE TABLE IF NOT EXISTS Course(id INT PRIMARY KEY,name VARCHAR(20))"
#sql= "INSERT INTO Course(id, name)VALUES(1,'Python'),(2,'Java'),(3,'C'),(4,'C++'),(5,'MySQL')"
sql="select * from Course"
cur.execute(sql)

# rows=cur.fetchone() #one row
# print(rows)

rows= cur.fetchall()#all rows
for i in rows:
   print(i)

# rows=cur.fetchmany(2)#any rows
# for i in rows:
# print(i)
conn.commit()
conn.close()