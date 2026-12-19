from sqlmodel import select

from app.model.proveedor import Proveedor

from ..schema.proveedor import ProveedorRead, ProveedorUpdate, ProveedorCreate
from typing import Optional
from sqlmodel import Session


db_proveedores: list[ProveedorRead] = []
id_counter = 1

def crear(data: ProveedorCreate, session: Session) -> ProveedorRead:
    proveedor = Proveedor(**data.model_dump())
    session.add(proveedor)
    session.commit()
    session.refresh(proveedor)
    return ProveedorRead(**proveedor.model_dump())

def obtener_todos(skip: int, limit: int, activo: bool | None, session: Session) -> list[ProveedorRead]:
  
   query = select(Proveedor)
   if activo is not None:
       query = query.where(Proveedor.activo == activo)
   proveedores = session.exec(query.offset(skip).limit(limit)).all()
   return [ProveedorRead(**p.model_dump()) for p in proveedores]

def obtener_por_id(id: int) -> ProveedorRead | None:
    for p in db_proveedores:
        if p.id == id:
            return p
    return None

def actualizar_total(id: int, data: ProveedorRead) -> Optional[ProveedorRead]:

    for index, p in enumerate(db_proveedores):
        if p.id == id:
            proveedor_actualizado = ProveedorRead(id=id, **data.model_dump(exclude={'id'}))
            db_proveedores[index] = proveedor_actualizado
            return proveedor_actualizado
    return None

def desactivar(id: int) -> Optional[ProveedorRead]:
    for index, p in enumerate(db_proveedores):
        if p.id == id:
            proveedor_actualizado = p.model_copy(update={"activo": False})
            db_proveedores[index] = proveedor_actualizado
            return proveedor_actualizado
    return None
