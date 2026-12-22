from pydantic import BaseModel, Field
from typing import Annotated, Optional


class ProductoBase(BaseModel):
    nombre: Annotated[str, Field(..., examples=["Silla de Oficina"])]
    categoria: Annotated[str, Field(..., pattern=r"^[A-Z]{3}-\d{2}$", examples=["MUE-01"])]
    precio: Annotated[float, Field(gt=0, examples=[150.50])]
    stock: Annotated[int, Field(ge=0, examples=[20])]
    stock_minimo: Annotated[int, Field(ge=0, examples=[5])]
    activo: Annotated[bool, Field(default=True)]


class ProductoCreate(ProductoBase):
    pass  # Exige todos los campos obligatorios de Base


class ProductoUpdate(BaseModel):
    # Opcional: Se usa si en el futuro se implementa PATCH (actualización parcial)
    nombre: Annotated[Optional[str], Field(None, examples=["Silla de Oficina"])] = None
    categoria: Annotated[Optional[str], Field(None, pattern=r"^[A-Z]{3}-\d{2}$", examples=["MUE-01"])] = None
    precio: Annotated[Optional[float], Field(None, gt=0, examples=[150.50])] = None
    stock: Annotated[Optional[int], Field(None, ge=0, examples=[20])] = None
    stock_minimo: Annotated[Optional[int], Field(None, ge=0, examples=[5])] = None
    activo: Annotated[Optional[bool], Field(None)] = None


class ProductoRead(ProductoBase):
    id: int  # Contrato de salida: siempre incluye el ID generado


class ProductoStockResponse(BaseModel):
    stock: int
    bajo_stock_minimo: bool
    activo: bool
