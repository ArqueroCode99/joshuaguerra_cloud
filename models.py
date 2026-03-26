from pydantic import BaseModel
from typing import Optional

# Modelo Usuario
class Usuario(BaseModel):
    id: int
    nombre: str
    email: str

# Modelo Libro
class Libro(BaseModel):
    id: int
    titulo: str
    autor: str
    disponible: bool = True