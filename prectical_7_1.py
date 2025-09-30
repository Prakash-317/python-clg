import mysql.connector as m #connect
conn = m.connect(host="localhost",user="root",password="",database="spu") #database connect

c = conn.cursor() #cursor create

sql="SELECT * FROM `student`" #sql query

c.execute(sql)

data = c.fetchall()

print("Student No\tStudent Name\tStudent Gender\tStudent Marks")
total=0
for i in data:
    print(f"{i[0]}\t\t{i[1]}\t\t{i[2]}\t\t{i[3]}")
    total= total+i[3]

print(f'total is : {total}')