#main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import conectar_bd
from models import ProductoEntrada

# 1. Creamos la aplicación (nuestro restaurante)
app = FastAPI()

# 2. Permisos de Seguridad (CORS): Permite que nuestro Frontend hable con este Backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # En producción se pone la URL exacta, aquí permitimos todo para probar
    allow_methods=["*"],
    allow_headers=["*"],
)

# 6. RUTA GET: Cuando el Frontend pide ver los productos
@app.get("/productos")
def obtener_productos():
    with conectar_bd() as conn:
        cursor = conn.execute("SELECT * FROM productos")
        filas = cursor.fetchall()
        # Convertimos las filas de la base de datos a una lista de diccionarios
        return [dict(fila) for fila in filas]

# 7. RUTA POST: Cuando el Frontend envía un producto nuevo para guardar
@app.post("/productos")
def crear_producto(producto: ProductoEntrada):
    with conectar_bd() as conn:
        conn.execute(
            "INSERT INTO productos (nombre, precio) VALUES (?, ?)",
            (producto.nombre, producto.precio)
        )
        conn.commit() # Guardamos los cambios permanentemente
    return {"mensaje": "Producto guardado con éxito"}

#aquí voy
@app.delete("/productos/{producto_id}")
def eliminar_producto(producto_id: int):
    with conectar_bd() as conn:
        conn.execute(
            "DELETE FROM productos WHERE id = ?",
            (producto_id,)
            
        )
        conn.commit()
    return {"mensaje": "Producto eliminado con éxito"}
