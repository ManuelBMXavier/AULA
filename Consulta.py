import sqlite3

# Conecta ao BD (cria se não existir)
connection = sqlite3.connect("database.sqlite")
cursor = connection.cursor()

cursor.execute("SELECT * FROM User WHERE login = ? AND password = ?",
               ("admin", "123456"))

user = cursor.fetchone()

print(user)

connection.close()