import mysql.connector
conn=mysql.connector.connect(
    host="localhost",
    user="root",
    password="minhamysql",
    database="db_test1",

)
cursor=conn.cursor()
cursor.execute("""CREATE TABLE tb_lb(id INT, name VARCHAR(50),book VARCHAR(50))""")
cursor.execute("""INSERT INTO tb_lb VALUES(1, 'MINHA', 'HOT CHOCOLATE ON THURSDAY')""")
cursor.execute("""INSERT INTO tb_lb VALUES(2, 'TAEHYUNG', 'VERITY')""")
cursor.execute("""INSERT INTO tb_lb VALUES(3, 'MINGYUE', 'IT ENDS WITH US')""")
cursor.execute("""INSERT INTO tb_lb VALUES(1, 'SONG KANG', 'IT STARTS WITH US')""")
conn.commit()
cursor.execute("SELECT*FROM tb_lb")
for row in cursor.fetchall:
    print(row)
conn.close()