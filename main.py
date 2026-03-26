from fastapi import FastAPI, HTTPException
from typing import List
from models import Usuario, Libro
from database import usuarios_db, libros_db

app = FastAPI(title="API de Usuarios y Libros", version="1.0")

# ---------------------- USUARIOS ----------------------

@app.get("/usuarios", response_model=List[Usuario])
def obtener_usuarios():
    return usuarios_db

@app.get("/usuarios/{usuario_id}", response_model=Usuario)
def obtener_usuario(usuario_id: int):
    for usuario in usuarios_db:
        if usuario.id == usuario_id:
            return usuario
    raise HTTPException(status_code=404, detail="Usuario no encontrado")

@app.post("/usuarios", response_model=Usuario)
def crear_usuario(usuario: Usuario):
    for u in usuarios_db:
        if u.id == usuario.id:
            raise HTTPException(status_code=400, detail="ID ya existe")
    usuarios_db.append(usuario)
    return usuario

@app.put("/usuarios/{usuario_id}", response_model=Usuario)
def actualizar_usuario(usuario_id: int, usuario: Usuario):
    for index, u in enumerate(usuarios_db):
        if u.id == usuario_id:
            usuarios_db[index] = usuario
            return usuario
    raise HTTPException(status_code=404, detail="Usuario no encontrado")

@app.delete("/usuarios/{usuario_id}")
def eliminar_usuario(usuario_id: int):
    for index, u in enumerate(usuarios_db):
        if u.id == usuario_id:
            usuarios_db.pop(index)
            return {"message": "Usuario eliminado"}
    raise HTTPException(status_code=404, detail="Usuario no encontrado")

# ---------------------- LIBROS ----------------------

@app.get("/libros", response_model=List[Libro])
def obtener_libros():
    return libros_db

@app.get("/libros/{libro_id}", response_model=Libro)
def obtener_libro(libro_id: int):
    for libro in libros_db:
        if libro.id == libro_id:
            return libro
    raise HTTPException(status_code=404, detail="Libro no encontrado")

@app.post("/libros", response_model=Libro)
def crear_libro(libro: Libro):
    for l in libros_db:
        if l.id == libro.id:
            raise HTTPException(status_code=400, detail="ID ya existe")
    libros_db.append(libro)
    return libro

@app.put("/libros/{libro_id}", response_model=Libro)
def actualizar_libro(libro_id: int, libro: Libro):
    for index, l in enumerate(libros_db):
        if l.id == libro_id:
            libros_db[index] = libro
            return libro
    raise HTTPException(status_code=404, detail="Libro no encontrado")

@app.delete("/libros/{libro_id}")
def eliminar_libro(libro_id: int):
    for index, l in enumerate(libros_db):
        if l.id == libro_id:
            libros_db.pop(index)
            return {"message": "Libro eliminado"}
    raise HTTPException(status_code=404, detail="Libro no encontrado")