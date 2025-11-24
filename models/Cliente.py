from models.Usuario import Usuario

class Cliente(Usuario):
    def __init__(self, nombre, email, password):
        super().__init__(nombre, email, password, "cliente")  # tipo cliente

    # Polimorfismo: cambia presentacion() del padre
    def presentacion(self):
        return f"Soy un cliente listo para comprar: {self.get_nombre()}"