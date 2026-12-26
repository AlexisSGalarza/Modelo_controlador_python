from fastapi import FastAPI
from pydantic import BaseModel


class Categoria(BaseModel):
    Id: int
    Nombre: str = ""
    Descripcion: str = ""

