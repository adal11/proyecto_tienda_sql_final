from crud_usuario import UsuarioCRUD
from models.Cliente import Cliente

crud = UsuarioCRUD()
user = Cliente("Adal", "adal@example.com", "1234")
crud.registrar_usuario(user)

print("Usuario creado!")
