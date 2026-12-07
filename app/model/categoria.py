from sqlmodel import Field
from typing import Optional
from app.schema.categoria.categoria import CategoriaBase

class Categoria(CategoriaBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    