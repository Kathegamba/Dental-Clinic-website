"""
Crea (o reinicia) la base de datos database.db a partir de database.sql
 
Uso:
    python db.py
 
Corre este script UNA SOLA VEZ para crear la base de datos, y de nuevo
solo si quieres borrar todo y empezar de cero (te va a pedir confirmación
si el archivo ya existe).
"""
 
import sqlite3
import os
 
BASE_DIR = os.path.dirname(__file__)
DB_PATH = os.path.join(BASE_DIR, "database.db")
SQL_PATH = os.path.join(BASE_DIR, "..", "database.sql")
 
if os.path.exists(DB_PATH):
    respuesta = input(
        "database.db ya existe. ¿Quieres borrarla y crearla de nuevo? (perderás los datos) [s/N]: "
    )
    if respuesta.strip().lower() != "s":
        print("Operación cancelada. No se modificó nada.")
        raise SystemExit
    os.remove(DB_PATH)
 
conn = sqlite3.connect(DB_PATH)
with open(SQL_PATH, encoding="utf-8") as f:
    conn.executescript(f.read())
conn.commit()
conn.close()
 
print(f"Base de datos creada con éxito en: {DB_PATH}")