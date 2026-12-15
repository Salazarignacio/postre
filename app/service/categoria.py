from typing import List, Optional

from app.core.database import get_session
from app.model.categoria import Categoria
from sqlmodel import Session, select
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
    categoria = session.get(Categoria, id)
    if not categoria:
        raise ValueError("Categoría no encontrada")
    encontrada =  CategoriaRead(**categoria.model_dump())
    return encontrada

def obtener_todas(skip: int, limit: int, session: Session) -> List[CategoriaRead]:
    categorias_list = session.exec(
        select(Categoria).offset(skip).limit(limit)
    ).all()
    categorias_read_list = [CategoriaRead(**categoria.model_dump()) for categoria in categorias_list]
    return categorias_read_list

""" def obtener_por_id(id: int) -> Optional[CategoriaRead]:
    for c in db_categorias:
        if c.id == id:
            return c
    return None


def actualizar_total(id: int, data: CategoriaCreate) -> Optional[CategoriaRead]:
    for index, c in enumerate(db_categorias):
        if c.id == id:
            actualizada = CategoriaRead(id=id, **data.model_dump())
            db_categorias[index] = actualizada
            return actualizada
    return None


def desactivar(id: int) -> Optional[CategoriaRead]:
    for index, c in enumerate(db_categorias):
        if c.id == id:
            c_dict = c.model_dump()
            c_dict["activo"] = False
            actualizada = CategoriaRead(**c_dict)
            db_categorias[index] = actualizada
            return actualizada
    return None
 """