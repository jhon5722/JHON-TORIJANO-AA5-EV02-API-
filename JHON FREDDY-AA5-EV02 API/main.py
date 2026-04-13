from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI(title="API de Productos - Evidencia GA7-220501096-AA5-EV02")

class Producto(BaseModel):
    id: int
    nombre: str
    precio: float
    descripcion: Optional[str] = None

# Base de datos simulada en memoria
db_productos = [
    {"id": 1, "nombre": "Laptop", "precio": 1200.0, "descripcion": "Computadora portátil de alto rendimiento"},
    {"id": 2, "nombre": "Mouse", "precio": 25.0, "descripcion": "Mouse inalámbrico ergonómico"}
]

@app.get("/", tags=["Root"])
def read_root():
    return {"mensaje": "Bienvenido a la API de Productos - Evidencia GA7"}

@app.get("/productos", response_model=List[Producto], tags=["Productos"])
def obtener_productos():
    return db_productos

@app.get("/productos/{producto_id}", response_model=Producto, tags=["Productos"])
def obtener_producto(producto_id: int):
    producto = next((p for p in db_productos if p["id"] == producto_id), None)
    if not producto:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return producto

@app.post("/productos", response_model=Producto, status_code=201, tags=["Productos"])
def crear_producto(producto: Producto):
    if any(p["id"] == producto.id for p in db_productos):
        raise HTTPException(status_code=400, detail="El ID del producto ya existe")
    db_productos.append(producto.dict())
    return producto

@app.put("/productos/{producto_id}", response_model=Producto, tags=["Productos"])
def actualizar_producto(producto_id: int, producto_actualizado: Producto):
    for idx, p in enumerate(db_productos):
        if p["id"] == producto_id:
            db_productos[idx] = producto_actualizado.dict()
            return producto_actualizado
    raise HTTPException(status_code=404, detail="Producto no encontrado")

@app.delete("/productos/{producto_id}", tags=["Productos"])
def eliminar_producto(producto_id: int):
    for idx, p in enumerate(db_productos):
        if p["id"] == producto_id:
            del db_productos[idx]
            return {"mensaje": f"Producto con ID {producto_id} eliminado correctamente"}
    raise HTTPException(status_code=404, detail="Producto no encontrado")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
