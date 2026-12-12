from sqlmodel import SQLModel, Field
from typing import Optional
from app.schema.categoria import CategoriaBase


class Categoria(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    codigo: str 
    descripcion: str
    activo: bool = True
    