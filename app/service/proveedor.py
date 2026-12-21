from sqlmodel import select

from app.model.proveedor import Proveedor

from ..schema.proveedor import ProveedorRead, ProveedorUpdate, ProveedorCreate
from typing import Optional
from sqlmodel import Session


db_proveedores: list[ProveedorRead] = []
id_counter = 1

def existe_codigo(codigo: str, excluir_id: Optional[int] = None, session: Session = None) -> bool:
    query = select(Proveedor).where(Proveedor.codigo == codigo)
    if excluir_id is not None:
        query = query.where(Proveedor.id != excluir_id)
    proveedor_existente = session.exec(query).first()
    return proveedor_existente is not None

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

def obtener_por_id(id: int, session: Session) -> ProveedorRead | None:
    proveedor = session.get(Proveedor, id)
    if proveedor is not None and proveedor.activo:
        return ProveedorRead(**proveedor.model_dump())

def actualizar_total(id: int, data: ProveedorRead, session: Session) -> Optional[ProveedorRead]:
    proveedor = session.get(Proveedor, id)

    for key, value in data.model_dump().items():
        setattr(proveedor, key, value)
    session.commit()
    session.refresh(proveedor)
    return ProveedorRead(**proveedor.model_dump())

def desactivar(id: int, session: Session) -> Optional[ProveedorRead]:
    proveedor = session.get(Proveedor, id)
    if proveedor is not None:
        proveedor.activo = False
        session.commit()
        session.refresh(proveedor)
        return ProveedorRead(**proveedor.model_dump())
  