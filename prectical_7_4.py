import mysql.connector as m
conn = m.connect(host="localhost",user="root",password="",database="spu")
c = conn.cursor()

sql="select * from student where smarks=(select max(smarks) from student)"

c.execute(sql)

data = c.fetchall()

print("Student No\tStudent Name\tStudent Gender\tStudent Marks")
for i in data:
    print(f"{i[0]}\t\t{i[1]}\t\t{i[2]}\t\t{i[3]}")