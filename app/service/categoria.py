from typing import List, Optional

from app.model.categoria import Categoria
from sqlmodel import Session, select, col
from app.schema.categoria import CategoriaCreate, CategoriaRead

class CategoriaNoEncontrada(Exception):
    pass
class CategoriaYaExiste(Exception):
    pass

def obtener_por_codigo(codigo: str, excluir_id: Optional[int] = None, session: Session = None) -> Optional[CategoriaRead]:
    query = select(Categoria).where(col(Categoria.codigo) == codigo)
    if excluir_id is not None:
        query = query.where(col(Categoria.id) != excluir_id)
    categoria = session.exec(query).first()
    if not categoria:
        return None
    encontrada = CategoriaRead(**categoria.model_dump())
    return encontrada

def crear(data: CategoriaCreate, session: Session) -> CategoriaRead:
    if obtener_por_codigo(data.codigo, session=session):
        raise CategoriaYaExiste(
            f"Código '{data.codigo}' ya existe"
        )
    db_categoria = Categoria(**data.model_dump())
    session.add(db_categoria)
    session.commit()
    session.refresh(db_categoria)

    return CategoriaRead(**db_categoria.model_dump())


def obtener_por_id(id: int, session: Session) -> Optional[CategoriaRead]:
    categoria = session.exec(select(Categoria)
    .where(col(Categoria.id) == id).where(col(Categoria.activo) == True)).first()
    if not categoria:
        raise CategoriaNoEncontrada(
            "Categoría no encontrada"
        )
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

def actualizar_total(id: int, data: CategoriaCreate, session: Session) -> Optional[CategoriaRead]:
    
    categoria_db = session.get(Categoria, id)
    if not categoria_db or not categoria_db.activo:
        raise CategoriaNoEncontrada(
            "Categoría no encontrada"
        )
    if obtener_por_codigo(data.codigo, excluir_id=id, session=session):
        raise CategoriaYaExiste(
            f"Código '{data.codigo}' ya existe"
        )
    for key, value in data.model_dump().items():
        setattr(categoria_db, key, value)
    session.add(categoria_db)
    session.commit()
    session.refresh(categoria_db)
    return CategoriaRead(**categoria_db.model_dump())


def desactivar(id: int, session: Session) -> Optional[CategoriaRead]:
    categoria = session.exec(select(Categoria)
    .where(col(Categoria.id) == id).where(col(Categoria.activo) == True)).first()
    if not categoria:
        raise CategoriaNoEncontrada(
            "Categoría no encontrada"
        )
    categoria.activo = False
    session.add(categoria)
    session.commit()
    session.refresh(categoria)
    return CategoriaRead(**categoria.model_dump())
 