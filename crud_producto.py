from db import Database
from models.Producto import Producto

class ProductoCRUD:
    def __init__(self):
        self.db = Database()

    # CREATE
    def insertar_producto(self, producto: Producto):
        sql = "INSERT INTO productos (nombre, precio, stock) VALUES (%s, %s, %s)"
        self.db.query(sql, (producto.get_nombre(), producto.get_precio(), producto.get_stock()))
        self.db.commit()
        print("Producto agregado correctamente")

    # READ
    def obtener_productos(self):
        sql = "SELECT * FROM productos"
        result = self.db.query(sql)
        return result.fetchall()

    # UPDATE
    def actualizar_stock(self, id_producto, nuevo_stock):
        sql = "UPDATE productos SET stock = %s WHERE id = %s"
        self.db.query(sql, (nuevo_stock, id_producto))
        self.db.commit()
        print("Stock actualizado correctamente")

    # DELETE
    def eliminar_producto(self, id_producto):
        sql = "DELETE FROM productos WHERE id = %s"
        self.db.query(sql, (id_producto,))
        self.db.commit()
        print("Producto eliminado correctamente")