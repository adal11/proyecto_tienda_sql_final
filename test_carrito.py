from models.Producto import Producto
from models.Carrito import Carrito

p1 = Producto("Mouse", 200, 2)
p2 = Producto("Laptop", 15000, 5)

carrito = Carrito()
carrito.agregar_producto(p1, 2)
carrito.agregar_producto(p2, 1)

print(carrito.mostrar_carrito())
print("Total:", carrito.calcular_total())
