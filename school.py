import sqlite3
conn=sqlite3.connect('school.db')
cur=conn.cursor()
cur.execute('CREATE TABLE IF NOT EXISTS students(id INTEGER , name TEXT , age INTEGER)')
"""
students = [(2, 'Ali', 21), (3, 'Mina', 19), (4, 'Reza', 22)]
#cur.executemany('INSERT INTO students VALUES(?,?,?)',students)
conn.commit()
cur.execute('SELECT name FROM students')
row=cur.fetchall()
for i in row:
 print(i)
cur.execute('SELECT * FROM students WHERE age<21')
age=cur.fetchall()
for i in age:
 print(i[1],':',i[2])
cur.execute('SELECT * FROM students WHERE name="Mina"')
name=cur.fetchall()
for i in name:
 print(i)
cur.execute('UPDATE students SET age=20 WHERE name="Mina"')
conn.commit()
cur.execute('SELECT * FROM students')
n=cur.fetchall()
for i in n:
 print(i[1])
cur.execute('DELETE FROM students WHERE name="liana"')
conn.commit()
cur.execute('SELECT * FROM students')
p=cur.fetchall()
for i in p:
 print(i[1])"""
cur.execute('DELETE FROM students')
students = [(2, 'Ali', 21), (3, 'Mina', 19), (4, 'Reza', 22)]
cur.executemany('INSERT INTO students VALUES(?,?,?)',students)
conn.commit()
cur.execute('UPDATE students SET age=20 WHERE name="Mina"')
conn.commit()
cur.execute('SELECT * FROM students')
row=cur.fetchall()
for i in row:
 print(i[1],'-',i[2])
conn.close()