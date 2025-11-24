# test_usuario.py - Prueba rápida de la clase Usuario

from models.Usuario import Usuario

user = Usuario("Adal", "adal@example.com", "1234", "cliente")

print(user.get_nombre())      # Debe mostrar: Adal
print(user.presentacion())    # Debe mostrar: Soy un usuario genérico: Adal
