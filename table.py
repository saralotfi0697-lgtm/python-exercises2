import sqlite3
conn=sqlite3.connect('school.db')
cur=conn.cursor()
cur.execute('CREATE TABLE IF NOT EXISTS students (id INTEGER,name TEXT,age INTEGER)')

cur.execute('DELETE FROM students')
conn.commit()
students=[(1,'Ali',20),(2,'Reza',19),(3,'Zahra',21),(4,'Sara',17),(5,'Amir',32)]
cur.executemany('INSERT INTO students VALUES (?,?,?)',students)
conn.commit()
cur.execute('SELECT * FROM students ORDER BY age ASC')
row=cur.fetchall()
for i in row:
    print(i)
print('----')
cur.execute('SELECT name FROM students ORDER BY age DESC LIMIT 3')
row=cur.fetchall()
for i in row:
    print(i[0])
print('----')
cur.execute('SELECT name FROM students ORDER BY name')
name=cur.fetchall()
for i in name:
    print(i[0])