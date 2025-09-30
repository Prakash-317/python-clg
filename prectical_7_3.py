import mysql.connector as m
conn = m.connect(host="localhost",user="root",password="",database="spu")
c = conn.cursor()

x = input("Enter Student gender : ")

sql = f"SELECT * FROM student WHERE sgender='{x}'"
c.execute(sql)
data = c.fetchall()
if len(data)>1:
    print("Student No\tStudent Name\tStudent Gender\tStudent Marks")
    for i in data:
        print(f"{i[0]}\t\t{i[1]}\t\t{i[2]}\t\t{i[3]}")
else:
    print("No Record Found")    