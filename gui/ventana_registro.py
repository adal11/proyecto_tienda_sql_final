from tkinter import *
from crud_usuario import UsuarioCRUD
from models.Cliente import Cliente

def ventana_registro():
    root = Tk()
    root.title("Registro de cliente")
    root.geometry("300x220")

    Label(root, text="Nombre").pack(pady=5)
    e_nombre = Entry(root)
    e_nombre.pack()

    Label(root, text="Email").pack(pady=5)
    e_email = Entry(root)
    e_email.pack()

    Label(root, text="Password").pack(pady=5)
    e_pass = Entry(root, show="*")
    e_pass.pack()

    mensaje = Label(root, text="")
    mensaje.pack(pady=5)

    def registrar():
        nombre = e_nombre.get()
        email = e_email.get()
        password = e_pass.get()

        user = Cliente(nombre, email, password)
        crud = UsuarioCRUD()
        crud.registrar_usuario(user)

        mensaje.config(text="Registro exitoso!")
    
    Button(root, text="Registrar", command=registrar).pack(pady=10)
    root.mainloop()