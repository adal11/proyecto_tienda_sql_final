from db import Database
from models.Usuario import Usuario

class UsuarioCRUD:
    def __init__(self):
        self.db = Database()

    def registrar_usuario(self, usuario: Usuario):
        sql = "INSERT INTO usuarios (nombre, email, password, tipo) VALUES (%s, %s, %s, %s)"
        self.db.query(sql, (usuario.get_nombre(), usuario.get_email(), usuario._Usuario__password, usuario.get_tipo()))
        self.db.commit()
        print("Usuario registrado correctamente")

    def verificar_login(self, email, password):
        sql = "SELECT id, nombre, tipo FROM usuarios WHERE email=%s AND password=%s"
        result = self.db.query(sql, (email, password))
        return result.fetchone()