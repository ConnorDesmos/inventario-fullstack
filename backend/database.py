#database.py
import sqlite3
# 3. Conectamos a la base de Datos (si no existe el archivo, SQLite lo crea solo)
def conectar_bd():
    conexion = sqlite3.connect("inventario.db")
    conexion.row_factory = sqlite3.Row # Esto permite leer los datos por nombre de columna
    return conexion

# 4. Creamos la tabla si es la p rimera vez que arranca el programa
with conectar_bd() as conn:
    conn.execute("""
        CREATE TABLE IF NOT EXISTS productos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            precio REAL NOT NULL
        )
    """)
    
    