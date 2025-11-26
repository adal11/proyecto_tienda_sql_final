from tkinter import *
from crud_producto import ProductoCRUD
from models.Producto import Producto
from db import Database  

#vendedor@example.com 
# #1234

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

    # AQUÍ SOLO BOTÓN
    Button(root, text="Ver productos", command=ventana_ver_productos).pack(pady=5)

    root.mainloop()


# -------------------- YA FUERA DE ventana_vendedor() --------------------

def ventana_ver_productos():
    win = Toplevel()
    win.title("Productos publicados")
    win.geometry("400x300")

    crud = ProductoCRUD()
    db = Database()
    productos = crud.obtener_productos()

    lista = Listbox(win)
    lista.pack(fill=BOTH, expand=True)

    for p in productos:
        lista.insert(END, f"{p[0]} - {p[1]} (${p[2]}) Stock: {p[3]})")

    # ----- EDITAR -----
    def editar_producto():
        seleccion = lista.get(ACTIVE)
        id_prod = int(seleccion.split(" ")[0])

        win2 = Toplevel()
        win2.title("Editar producto")

        Label(win2, text="Nuevo nombre").pack()
        e_nombre = Entry(win2) ; e_nombre.pack()
        Label(win2, text="Nuevo precio").pack()
        e_precio = Entry(win2) ; e_precio.pack()
        Label(win2, text="Nuevo stock").pack()
        e_stock = Entry(win2) ; e_stock.pack()

        def guardar_edicion():
            nuevo_nombre = e_nombre.get()
            nuevo_precio = float(e_precio.get())
            nuevo_stock = int(e_stock.get())

            sql = "UPDATE productos SET nombre=%s, precio=%s, stock=%s WHERE id=%s"
            db.query(sql, (nuevo_nombre, nuevo_precio, nuevo_stock, id_prod))
            db.commit()

            win2.destroy()
            win.destroy()
            ventana_ver_productos()

        Button(win2, text="Guardar", command=guardar_edicion).pack(pady=5)

    Button(win, text="Editar producto", command=editar_producto).pack(pady=5)

    # ---- ELIMINAR ----
    def eliminar_producto():
        seleccion = lista.get(ACTIVE)
        id_prod = int(seleccion.split(" ")[0])
        sql = "DELETE FROM productos WHERE id=%s"
        db.query(sql, (id_prod,))
        db.commit()

        win.destroy()
        ventana_ver_productos()

    Button(win, text="Eliminar producto", command=eliminar_producto).pack(pady=5)
