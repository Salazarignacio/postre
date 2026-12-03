from sqlmodel import SQLModel, Field
from typing import Optional

class CategoriaBase(SQLModel):
    id: Optional[int] = Field(default=None, primary_key=True)
    