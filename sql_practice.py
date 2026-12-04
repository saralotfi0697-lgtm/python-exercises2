import sqlite3
conn=sqlite3.connect('school.db')
cur=conn.cursor()
#cur.execute('CREATE TABLE students (id INTEGER , name TEXT , age INTEGER)')
cur.execute('INSERT INTO students VALUES(1,"Sara",20)')
cur.execute('INSERT INTO students VALUES(2,"Ali",19)')
cur.execute('INSERT INTO students VALUES(3,"Amir",21)')
cur.execute('SELECT * FROM students')
row=cur.fetchall()
for i in row:
 print(i)
conn.commit()
conn.close()