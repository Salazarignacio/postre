from app.schema.producto  import ProductoBase
from sqlmodel import Field, SQLModel
from typing import Optional


class Producto(SQLModel, table=True):
    id : Optional[int] = Field(default=None, primary_key=True)
    nombre: str 
    categoria: str 
    precio: float 
    stock: int 
    stock_minimo: int 
    activo: bool = True