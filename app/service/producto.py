from typing import List, Optional
from ..schema.producto import ProductoCreate, ProductoRead
from sqlmodel import Session, select
from app.model.producto import Producto

# Simulamos que la BD guarda objetos tipo ProductoRead (con ID asignado)
db_productos: List[ProductoRead] = []
id_counter = 1


def crear(data: ProductoCreate, session: Session) -> ProductoRead:
    db_producto = Producto(**data.model_dump())
    session.add(db_producto)
    session.commit()
    session.refresh(db_producto)
    return ProductoRead(**db_producto.model_dump())

def obtener_todos(skip: int, limit: int, session: Session) -> List[ProductoRead]:
    productos_list = session.exec(select(Producto).where(Producto.activo == True).offset(skip).limit(limit)).all()
    productos_read_list = [ProductoRead(**producto.model_dump()) for producto in productos_list]
    return productos_read_list
  
def obtener_por_id(id: int, session: Session) -> Optional[ProductoRead]:
    producto = session.get(Producto, id)
    if producto is not None and producto.activo:
        return ProductoRead(**producto.model_dump())
    return None


def actualizar_total(id: int, data: ProductoCreate, session: Session) -> Optional[ProductoRead]:
    producto = session.get(Producto, id)
    if producto is None or not producto.activo:
        return None

    # Actualizamos todos los campos
    for key, value in data.model_dump().items():
        setattr(producto, key, value)

    session.add(producto)
    session.commit()
    session.refresh(producto)
    return ProductoRead(**producto.model_dump())


def desactivar(id: int, session: Session) -> Optional[ProductoRead]:
    producto = session.get(Producto, id)
    if producto is None or not producto.activo:
        return None

    producto.activo = False
    session.add(producto)
    session.commit()
    session.refresh(producto)
    return ProductoRead(**producto.model_dump())


def obtener_estado_stock(id: int, session: Session) -> Optional[dict]:
    producto = obtener_por_id(id, session)
    if not producto:
        return None

    alerta_stock = producto.stock < producto.stock_minimo

    return {
        "stock": producto.stock,
        "bajo_stock_minimo": alerta_stock,
        "activo": producto.activo,
    }
