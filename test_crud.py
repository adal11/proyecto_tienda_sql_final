from models.Producto import Producto
from crud_producto import ProductoCRUD

crud = ProductoCRUD()

# 1. INSERTAR
p = Producto("Teclado", 350, 10)
crud.insertar_producto(p)

# 2. LEER
productos = crud.obtener_productos()
for prod in productos:
    print(prod)

# 3. ACTUALIZAR STOCK
crud.actualizar_stock(1, 25)   # cambia el id según tabla

# 4. BORRAR
crud.eliminar_producto(2)     # cambia el id según tabla