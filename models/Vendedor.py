from models.Usuario import Usuario

class Vendedor(Usuario):
    def __init__(self, nombre, email, password):
        super().__init__(nombre, email, password, "vendedor")  # tipo vendedor

    # Polimorfismo
    def presentacion(self):
        return f"Soy un vendedor y publico productos: {self.get_nombre()}"