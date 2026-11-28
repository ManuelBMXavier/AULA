import sqlite3

# Conecta ao BD (cria se não existir)
connection = sqlite3.connect("database.sqlite")

cursor = connection.cursor()

cursor.execute("INSERT INTO User(login, password) VALUES(?,?)",
               ("Manuel","123456"))


connection.commit()

connection.close()

print("Feito")
