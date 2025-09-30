import mysql.connector as m
conn = m.connect(host="localhost",user="root",password="",database="spu")
c = conn.cursor()

x = int(input("Enter Student No : "))

sql =f"SELECT * FROM `student` WHERE sno like {x}"

if(c.execute(sql)):

    data = c.fetchall()

    print("Student No\tStudent Name\tStudent Gender\tStudent Marks")
    for i in data:
        print(f"{i[0]}\t\t{i[1]}\t\t{i[2]}\t\t{i[3]}")
else:
    print("No Record Found")