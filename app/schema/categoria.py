from sqlmodel import SQLModel, Field
from typing import Optional


class CategoriaBase(SQLModel):
    codigo: str = Field(..., regex=r"^[A-Z]{3}-\d{2}$", schema_extra={"example": ["MUE-01"]})
    descripcion: str = Field(..., min_length=3, schema_extra={"example": ["Muebles de Oficina"]})
    activo: bool = True


class CategoriaCreate(CategoriaBase):
    pass


class CategoriaUpdate(SQLModel):
    codigo: Optional[str] = Field(None, regex=r"^[A-Z]{3}-\d{2}$")
    descripcion: Optional[str] = Field(None, min_length=3)
    activo: Optional[bool] = None


class CategoriaRead(CategoriaBase):
    id: int
