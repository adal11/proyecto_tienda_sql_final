from models.Producto import Producto

class Carrito:
    def __init__(self):
        self.__items = []  

    def agregar_producto(self, producto: Producto, cantidad: int):
        if cantidad <= 0:
            print("Cantidad no válida")
            return
        self.__items.append((producto, cantidad))
        print(f"Se agregó {cantidad} x {producto.get_nombre()} al carrito")

    def mostrar_carrito(self):
        if not self.__items:
            return "Carrito vacío"
        
        texto = "Productos en el carrito:\n"
        total = 0
        for prod, cant in self.__items:
            subtotal = prod.get_precio() * cant
            texto += f"- {prod.get_nombre()} x{cant} = ${subtotal}\n"
            total += subtotal
        texto += f"\nTOTAL FINAL: ${total}"
        return texto

    def calcular_total(self):
        total = 0
        for prod, cant in self.__items:
            total += prod.get_precio() * cant
        return total