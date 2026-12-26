from modelo.categorias import Categoria
from fastapi import APIRouter, HTTPException
from conexion import conexion_db

router = APIRouter (prefix="/Categorias")

@router.get("")
def listar():
    with conexion_db() as conn:
        return conn.execute('select * from Categorias').fetchall()



@router.get("{id}")
def obtener(id: int):
    with conexion_db() as conn:
        fila = conn.execute("select * from categorias where id = %s", (id,)).fetchone()

        if fila is None:
            raise HTTPException(status_code=404, detail="Producto no encontrado")
        
        return fila


