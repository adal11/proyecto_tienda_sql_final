from datetime import datetime

class Compra:
    def __init__(self, id_cliente, total):
        self.__id_cliente = id_cliente
        self.__total = total
        self.__fecha = datetime.now()

    # GETTERS
    def get_id_cliente(self):
        return self.__id_cliente
    
    def get_total(self):
        return self.__total
    
    def get_fecha(self):
        return self.__fecha.strftime("%Y-%m-%d %H:%M:%S")

    def info(self):
        return f"Compra de cliente {self.__id_cliente} | Total: ${self.__total} | Fecha: {self.get_fecha()}"