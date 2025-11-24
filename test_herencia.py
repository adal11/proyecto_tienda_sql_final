from models.Cliente import Cliente
from models.Vendedor import Vendedor

c = Cliente("Juan", "juan@example.com", "1234")
v = Vendedor("Ana", "ana@example.com", "1234")

print(c.presentacion())   # Soy un cliente listo para comprar: Juan
print(v.presentacion())   # Soy un vendedor y publico productos: Ana
