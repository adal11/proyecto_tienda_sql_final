class Usuario:
    def __init__(self, nombre, email, password, tipo):
        self.__nombre = nombre        # atributo privado
        self.__email = email          # atributo privado
        self.__password = password    # atributo privado
        self.__tipo = tipo            # cliente / vendedor

    # ----- GETTERS -----
    def get_nombre(self):
        return self.__nombre
    
    def get_email(self):
        return self.__email
    
    def get_tipo(self):
        return self.__tipo

    # ----- SETTERS -----
    def set_nombre(self, nuevo):
        self.__nombre = nuevo

    def set_password(self, nueva):
        self.__password = nueva

    # ----- Método polimórfico (se modificará en clases hijas) -----
    def presentacion(self):
        return f"Soy un usuario genérico: {self.__nombre}"