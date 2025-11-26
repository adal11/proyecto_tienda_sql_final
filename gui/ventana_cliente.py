from tkinter import *
from crud_producto import ProductoCRUD
from db import Database
from gui.ventana_carrito import ventana_carrito
from gui.ventana_historial import ventana_historial

def ventana_cliente(id_usuario, nombre):
    root = Tk()
    root.title("Cliente: " + nombre)
    root.geometry("450x350")

    crud = ProductoCRUD()
    productos = crud.obtener_productos()

    Label(root, text="Productos disponibles", font=("Arial", 12, "bold")).pack()

    lista = Listbox(root)
    lista.pack(fill=BOTH, expand=True)

    # mostrar productos
    for prod in productos:
        lista.insert(END, f"{prod[0]} - {prod[1]} (${prod[2]}) Stock: {prod[3]}")

    def agregar_carrito():
        seleccion = lista.get(ACTIVE)  # ejemplo: “3 - Teclado ($300) Stock: 10”
        id_prod = int(seleccion.split(" ")[0])  # tomar ID

        db = Database()
        sql = "INSERT INTO carrito (id_usuario, id_producto, cantidad) VALUES (%s, %s, 1)"
        db.query(sql, (id_usuario, id_prod))
        db.commit()

        etiqueta.config(text="Producto agregado al carrito!")

    Button(root, text="Agregar al carrito", command=agregar_carrito).pack(pady=10)
    Button(root, text="Ver carrito", command=lambda: ventana_carrito(id_usuario)).pack(pady=5)
    Button(root, text="Historial de compras", command=lambda: ventana_historial(id_usuario)).pack(pady=5)

    etiqueta = Label(root, text="")
    etiqueta.pack()

    root.mainloop()