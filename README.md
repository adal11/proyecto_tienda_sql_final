# Proyecto Tienda SQL 

Este proyecto es una aplicacion de escritorio hecha con **Python (Tkinter)** y **MySQL**.  
Simula una tienda basica con **login, registro de clientes, roles (cliente y vendedor)** y un **carrito de compras**.

---

## Funcionalidades principales

✔ Inicio de sesion con validacion en MySQL  
✔ Registro de nuevos clientes  
✔ Control de acceso segun el tipo de usuario  
✔ Cliente:
- Ver productos
- Agregar al carrito
- Ver total del carrito
- Confirmar compra (se guarda en tabla `compras`)

✔ Vendedor:
- Publicar nuevos productos
- Ver productos publicados
- Editar productos
- Eliminar productos 

---

## Base de datos utilizada

Base de datos: `tienda`

Tablas principales:

| Tabla | Funcion |
|-------|--------|
| usuarios | login / registro |
| productos | los productos de la tienda |
| carrito | productos agregados temporalmente |
| compras | historial de compras |

---

## Cómo ejecutar el proyecto

1. Clonar este repositorio
2. Activar entorno virtual: venv\Scripts\activate
3. Ejecutar el login: python -m gui.login

---

## Vendedor de prueba

| Correo | Password | Rol |
|-------|---------|------|
| vendedor@example.com | 1234 | vendedor |

---

## Librerias utilizadas
pip install mysql-connector-python
Tkinter ya viene con Python.


