import mysql.connector

class Database:
    def __init__(self):
        try:
            self.cnx = mysql.connector.connect(
                host="localhost",
                user="root",
                password="1819ad2107al",  # <-- CAMBIA ESTO
                database="tienda"        # <-- Debe existir ya en MySQL
            )
            self.cursor = self.cnx.cursor()
            print("Conexión exitosa a MySQL")
        except mysql.connector.Error as err:
            print(f"Error al conectar: {err}")

    def query(self, sql, params=None):
        """Ejecución de consultas SQL (SELECT, INSERT, UPDATE, DELETE)"""
        self.cursor.execute(sql, params or ())
        return self.cursor

    def commit(self):
        """Confirma los cambios (INSERT/UPDATE/DELETE)"""
        self.cnx.commit()

    def close(self):
        """Cierra la conexión para evitar fugas de memoria"""
        self.cursor.close()
        self.cnx.close()