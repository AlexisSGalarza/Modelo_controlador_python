from fastapi import FastAPI , HTTPException
from conexion import conexion_db
import logging as lo
from controlador.categorias import router


app = FastAPI()
app.include_router(router)

@app.get("/health")
def health():
    try:
        with conexion_db() as conn:
            conn.execute("select 1")
            return{"api":"ok","db":"ok"}
    except Exception:
        lo.Logger.exception("fallo el helat de la base de datos")
        raise HTTPException(status_code=503,detail="Base de datos no disponible")