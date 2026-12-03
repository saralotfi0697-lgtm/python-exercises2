import sqlite3
conn=sqlite3.connect('school.db')
cur=conn.cursor()
cur.execute("SELECT * FROM students")
row=cur.fetchall()
print(row)
conn.close()