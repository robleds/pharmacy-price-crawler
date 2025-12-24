import sqlite3

conn = sqlite3.connect('drogasil.sqlite3')
cursor = conn.cursor()

# lendo as tabelas
#------------------
#~cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
#------------------

# lendo os dados de produto
#~cursor.execute("SELECT * FROM produto;")

# lendo os dados de historico
#~
cursor.execute("SELECT * FROM historico;")

for linha in cursor.fetchall():
    print(linha)

conn.close()
