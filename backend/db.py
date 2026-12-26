"""
Módulo de conexión a la base de datos.
 
IMPORTANTE: este archivo NO crea la base de datos ni ejecuta nada por sí solo.
Solo entrega una conexión nueva cada vez que se le pide (get_connection).
Para crear/reiniciar la base de datos usa init_db.py una sola vez.
"""
 
import sqlite3
import os
 
DB_PATH = os.path.join(os.path.dirname(__file__), "database.db")
 
 
def get_connection():
    """Abre una conexión nueva a la base de datos SQLite.
 
    Se usa dentro de cada endpoint de Flask, y siempre se debe cerrar
    (conn.close()) al terminar de usarla.
    """
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row  # permite acceder a columnas por nombre: fila["nombres"]
    return conn