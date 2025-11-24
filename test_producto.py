from models.Producto import Producto

p = Producto("Laptop", 15000, 5)
print(p.info())

p.set_precio(20000)
p.set_stock(3)
print(p.info())