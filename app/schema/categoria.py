from pydantic import BaseModel, Field, StringConstraints
from typing import Optional, Annotated


class CategoriaBase(BaseModel):
    codigo: Annotated[str,StringConstraints(strip_whitespace=True)] = Field(..., pattern=r"^[A-Z]{3}-\d{2}$", examples=["MUE-01"])
    descripcion: Annotated[str, StringConstraints(strip_whitespace=True)] = Field(..., min_length=3, examples=["Muebles de Oficina"])    
    activo: Annotated[bool, Field(default=True)]


class CategoriaCreate(CategoriaBase):
    pass


class CategoriaUpdate(BaseModel):
    codigo: Optional[Annotated[str, Field(None, pattern=r"^[A-Z]{3}-\d{2}$")]]
    descripcion: Optional[Annotated[str, Field(None, min_length=3)]] = None
    activo: Optional[Annotated[bool, Field(None)]] = True


class CategoriaRead(CategoriaBase):
    id: int
