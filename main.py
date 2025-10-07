import sqlite3 as sq

escola = sq.connect('escola.db')
cursor = escola.cursor()

cursor.execute("CREATE TABLE IF NOT EXISTS alunos (id INTEGER PRIMARY KEY, nome TEXT NOT NULL, idade INTEGER, email TEXT NOT NULL)")

# cursor.execute("INSERT INTO alunos VALUES(1,'Amanda',18,'tintiamanda@gmail.com')")
# cursor.execute("INSERT INTO alunos VALUES(2,'Ana',18,'usuariodedougl45@gmail.com')")
# cursor.execute("INSERT INTO alunos VALUES(3,'Lucas',19,'luquinhas@gmail.com')")
# cursor.execute("INSERT INTO alunos VALUES(4,'João',19,'jelao81@gmail.com')")
# cursor.execute("INSERT INTO alunos VALUES(5,'Priscila',17,'prisprisrm@gmail.com')")
# cursor.execute("INSERT INTO alunos VALUES(6,'Rafaela',17,'rafamaciel@gmail.com')")
# cursor.execute("INSERT INTO alunos VALUES(7,'Esther',19,'amominhamulherhope@gmail.com')")
# cursor.execute("INSERT INTO alunos VALUES(8,'Vitoria',17,'vitoriafreitas@gmail.com')")
# cursor.execute("INSERT INTO alunos VALUES(9,'Hope',16,'hopenamodather@gmail.com')")

cursor.execute("SELECT * FROM alunos")
# cursor.execute("SELECT * FROM alunos WHERE id=9 ")
# cursor.execute("UPDATE alunos SET nome = 'Nana' WHERE id=2")
# cursor.execute("DELETE FROM alunos WHERE id=3")

print('--------------------------------------------------------------------------------------------------------------')
print(cursor.fetchall())
print('--------------------------------------------------------------------------------------------------------------')

escola.commit()
