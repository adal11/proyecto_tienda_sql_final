from crud_usuario import UsuarioCRUD
from models.Cliente import Cliente

crud = UsuarioCRUD()
user = Cliente("Pedro", "pedro@example.com", "1234")  # tipo cliente

crud.registrar_usuario(user)

resultado = crud.verificar_login("pedro@example.com", "1234")
print(resultado)