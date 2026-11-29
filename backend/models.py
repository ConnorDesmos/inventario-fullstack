#models.py
from pydantic import BaseModel

# 5. Definimos el "molde" (esquema) de los datos que esperamos recibir del Frontend
class ProductoEntrada(BaseModel):
    nombre: str
    precio: float