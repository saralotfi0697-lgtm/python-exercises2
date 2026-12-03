import sqlite3
conn=sqlite3.connect('school.db')
cur=conn.cursor()
cur.execute('INSERT INTO students VALUES(1,"Sara",20)')
conn.commit()
conn.close()

