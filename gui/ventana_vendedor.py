from tkinter import *
from crud_producto import ProductoCRUD
from models.Producto import Producto

def ventana_vendedor(id_usuario, nombre):
    root = Tk()
    root.title("Vendedor: " + nombre)
    root.geometry("300x200")

    Label(root, text="Nombre del producto").pack()
    e_nombre = Entry(root)
    e_nombre.pack()

    Label(root, text="Precio").pack()
    e_precio = Entry(root)
    e_precio.pack()

    Label(root, text="Stock").pack()
    e_stock = Entry(root)
    e_stock.pack()

    mensaje = Label(root, text="")
    mensaje.pack()

    def guardar_producto():
        nombre = e_nombre.get()
        precio = float(e_precio.get())
        stock = int(e_stock.get())

        prod = Producto(nombre, precio, stock)
        crud = ProductoCRUD()
        crud.insertar_producto(prod)

        mensaje.config(text="Producto guardado")

    Button(root, text="Publicar producto", command=guardar_producto).pack(pady=10)

    def ver_publicados():
        productos = ProductoCRUD().obtener_productos()
        lista = Listbox(root)
        lista.pack(fill=BOTH, expand=True)
        for p in productos:
            lista.insert(END, f"{p[0]} - {p[1]} (${p[2]}) Stock: {p[3]})")

    Button(root, text="Ver mis productos", command=ver_publicados).pack(pady=5)

    root.mainloop()