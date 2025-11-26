from tkinter import *
from db import Database

def ventana_carrito(id_usuario):
    root = Tk()
    root.title("Carrito de compras")
    root.geometry("450x350")

    db = Database()
    
    # Traer productos del carrito del usuario
    sql = """
        SELECT c.id, p.nombre, p.precio, c.cantidad
        FROM carrito c
        JOIN productos p ON c.id_producto = p.id
        WHERE c.id_usuario = %s
    """
    result = db.query(sql, (id_usuario,))

    lista = Listbox(root)
    lista.pack(fill=BOTH, expand=True)

    total = 0

    for row in result.fetchall():
        id_carrito, nombre, precio, cantidad = row
        lista.insert(END, f"{nombre} - ${precio} x {cantidad}")
        total += precio * cantidad

    Label(root, text=f"Total: ${total}", font=("Arial", 12, "bold")).pack(pady=10)

    def vaciar_carrito():
        db.query("DELETE FROM carrito WHERE id_usuario = %s", (id_usuario,))
        db.commit()
        root.destroy()
        ventana_carrito(id_usuario)

    Button(root, text="Vaciar carrito", command=vaciar_carrito).pack(pady=5)

    def confirmar_compra():
        if total == 0:
            etiqueta.config(text="No hay productos")
            return
        
        sql = "INSERT INTO compras (id_usuario, total) VALUES (%s, %s)"
        db.query(sql, (id_usuario, total))
        db.commit()
        
        db.query("DELETE FROM carrito WHERE id_usuario = %s", (id_usuario,))
        db.commit()

        etiqueta.config(text="Compra registrada!")

    Button(root, text="Confirmar compra", command=confirmar_compra).pack(pady=5)
    etiqueta = Label(root, text="")
    etiqueta.pack()

    root.mainloop()