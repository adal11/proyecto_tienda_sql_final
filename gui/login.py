from tkinter import *
from crud_usuario import UsuarioCRUD

def ventana_login():
    root = Tk()
    root.title("Inicio de sesion")
    root.geometry("300x200")

    Label(root, text="Email").pack(pady=5)
    email_entry = Entry(root)
    email_entry.pack()

    Label(root, text="Password").pack(pady=5)
    pass_entry = Entry(root, show="*")
    pass_entry.pack()

    resultado_label = Label(root, text="")
    resultado_label.pack(pady=5)

    def login():
        email = email_entry.get()
        password = pass_entry.get()

        crud = UsuarioCRUD()
        user = crud.verificar_login(email, password)

        if user:  # login correcto
            root.destroy()  # cerrar login
            if user[2] == "cliente":
                from gui.ventana_cliente import ventana_cliente
                ventana_cliente(user[0], user[1])  # id y nombre
            elif user[2] == "vendedor":
                from gui.ventana_vendedor import ventana_vendedor
                ventana_vendedor(user[0], user[1])
        else:
            resultado_label.config(text="Credenciales incorrectas")

    Button(root, text="Entrar", command=login).pack(pady=10)

    root.mainloop()

if __name__ == "__main__":
    ventana_login()
