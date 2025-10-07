import sqlite3 as sq

escola = sq.connect('escola.db')
cursor = escola.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS alunos(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    idade INTEGER,
    email TEXT NOT NULL
)
""")
#cursor.execute ('INSERT INTO alunos (nome,idade,email) VALUES ("Pyetro Martins Da Silva" , 17, "Pietrodamassa@gmail.com")')
#cursor.execute ('INSERT INTO alunos (nome,idade,email) VALUES ("Kauã Pierre Herculano dos Santos" , 17, "Kauapiereeeeeee@gmail.com")')
#cursor.execute('INSERT INTO alunos (nome,idade,email) VALUES ("Arthur Rosa", 19, "Rosinhaa@gmail.com")')
#cursor.execute('INSERT INTO alunos (nome,idade,email) VALUES ("Ricardo Rodrigues Lima", 44, "Reidovs@gmail.com")')
#cursor.execute('INSERT INTO alunos (nome,idade,email) VALUES ("MIchael Jordan", 17, "imthegoat@gmail.com")')

# Operações (descomente uma por vez para testar)
#cursor.execute("SELECT * FROM alunos")
#cursor.execute("UPDATE alunos SET nome = 'Ayrton Senna' WHERE nome = 'Pyetro Martins Da Silva'")
cursor.execute("DELETE FROM alunos WHERE id = 26")

# Para ver resultados do SELECT
resultados = cursor.fetchall()
for linha in resultados:
    print(linha)

escola.commit()
escola.close()