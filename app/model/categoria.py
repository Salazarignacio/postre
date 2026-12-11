from sqlmodel import SQLModel, Field
from typing import Optional
from app.schema.categoria import CategoriaBase

class Categoria(CategoriaBase, Table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    