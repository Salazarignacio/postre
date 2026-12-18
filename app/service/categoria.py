from typing import List, Optional

from app.core.database import get_session
from app.model.categoria import Categoria
from sqlmodel import Session, select, col
from app.schema.categoria import CategoriaCreate, CategoriaRead

id_counter = 3


def probar() -> str:
    return "Hola, esto es una prueba de la función probar() en services.py"

def crear(data: CategoriaCreate, session: Session) -> CategoriaRead:
    db_categoria = Categoria(**data.model_dump())
    session.add(db_categoria)
    session.commit()
    session.refresh(db_categoria)

    return CategoriaRead(**db_categoria.model_dump())


def obtener_por_id(id: int, session: Session) -> Optional[CategoriaRead]:
    categoria = session.exec(select(Categoria)
    .where(col(Categoria.id) == id).where(col(Categoria.activo) == True)).first()
    if not categoria:
        raise ValueError("Categoría no encontrada")
    encontrada =  CategoriaRead(**categoria.model_dump())
    return encontrada

def obtener_todas(skip: int, limit: int, session: Session) -> List[CategoriaRead]:
    categorias_list = session.exec(
        select(Categoria)
        .where(col(Categoria.activo) == True)
        .order_by(col(Categoria.id))
        .offset(skip)
        .limit(limit)
    ).all()
    categorias_read_list = [CategoriaRead(**categoria.model_dump()) for categoria in categorias_list]
    return categorias_read_list

class CategoriaNoEncontrada(Exception):
    pass

def actualizar_total(id: int, data: CategoriaCreate, session: Session) -> Optional[CategoriaRead]:
    categoria = session.exec(select(Categoria)
    .where(col(Categoria.id) == id).where(col(Categoria.activo) == True)).first()
    if not categoria:
        raise CategoriaNoEncontrada("Categoría no encontrada")
    for key, value in data.model_dump().items():
        setattr(categoria, key, value)
    session.add(categoria)
    session.commit()
    session.refresh(categoria)
    return CategoriaRead(**categoria.model_dump())


def desactivar(id: int, session: Session) -> Optional[CategoriaRead]:
    categoria = session.exec(select(Categoria)
    .where(col(Categoria.id) == id).where(col(Categoria.activo) == True)).first()
    if not categoria:
        raise CategoriaNoEncontrada("Categoría no encontrada")
    categoria.activo = False
    session.add(categoria)
    session.commit()
    session.refresh(categoria)
    return CategoriaRead(**categoria.model_dump())
 