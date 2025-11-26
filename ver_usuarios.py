from db import Database

db = Database()
result = db.query("SELECT id, nombre, email, tipo FROM usuarios")
for row in result.fetchall():
    print(row)

db.close()
