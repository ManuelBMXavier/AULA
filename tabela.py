import sqlite3

# Conecta ao BD (cria se não existir)
connection = sqlite3.connect("database.sqlite")

cursor = connection.cursor()

command = '''
    CREATE TABLE IF NOT EXISTS User (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        login TEXT NOT NULL UNIQUE,
        password TEXT NOT NULL
        );
'''

cursor.execute(command)

connection.commit()

connection.close

print("Feito")