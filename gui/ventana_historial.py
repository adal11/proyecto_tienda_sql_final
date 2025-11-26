from tkinter import *
from db import Database

def ventana_historial(id_usuario):
    root = Tk()
    root.title("Historial de compras")
    root.geometry("400x300")

    db = Database()
    sql = "SELECT total, fecha FROM compras WHERE id_usuario = %s"
    result = db.query(sql, (id_usuario,))

    lista = Listbox(root)
    lista.pack(fill=BOTH, expand=True)

    for row in result.fetchall():
        total, fecha = row
        lista.insert(END, f"Total ${total} - {fecha}")

    root.mainloop()
