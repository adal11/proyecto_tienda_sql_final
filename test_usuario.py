# test_usuario.py - Prueba rápida de la clase Usuario

from models.Usuario import Usuario

user = Usuario("Adal", "adal@example.com", "1234", "cliente")

print(user.get_nombre())      
print(user.presentacion())    