from app.schema.producto  import ProductoBase
from sqlmodel import Field
from typing import Optional


class Producto(ProductoBase):
    id : Optional[int] = Field(default=None, primary_key=True)