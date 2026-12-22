from typing import Optional

from sqlmodel import Field, SQLModel


class Proveedor(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    codigo: str
    razon_social: str
    cuit: str
    email: str | None = ""
    telefono: str
    activo: bool = True