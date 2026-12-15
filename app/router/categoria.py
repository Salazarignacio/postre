from fastapi import APIRouter, HTTPException, Path, Query, status, Depends
from typing import List
from app.service import categoria as service
from app.schema import categoria as schema
from app.core.database import get_session
from sqlmodel import Session

router = APIRouter(prefix="/categorias", tags=["Categorías"])


@router.get(
    "/probar", status_code=status.HTTP_200_OK
)
def probar():
    return service.probar()

@router.post(
    "/", response_model=schema.CategoriaRead, status_code=status.HTTP_201_CREATED
)
def alta_categoria(categoria: schema.CategoriaCreate, session: Session = Depends(get_session)):
    return service.crear(categoria, session)

@router.get(
    "/{id}", response_model=schema.CategoriaRead, status_code=status.HTTP_200_OK
)
def detalle_categoria(id: int = Path(..., gt=0), session: Session = Depends(get_session)):
    try:
        categoria = service.obtener_por_id(id, session=session)
        return categoria
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail=str(e)
        )

@router.get(
    "/", response_model=List[schema.CategoriaRead], status_code=status.HTTP_200_OK
)
def listar_categorias(skip: int = Query(0, ge=0), limit: int = Query(10, le=50), session: Session = Depends(get_session)):
    return service.obtener_todas(skip, limit, session)

""" @router.get(
    "/", response_model=List[schema.CategoriaRead], status_code=status.HTTP_200_OK
)
def listar_categorias(skip: int = Query(0, ge=0), limit: int = Query(10, le=50)):
    return categoria.obtener_todas(skip, limit)


@router.get(
    "/{id}", response_model=schema.CategoriaRead, status_code=status.HTTP_200_OK
)
def detalle_categoria(id: int = Path(..., gt=0)):
    categoria = categoria.obtener_por_id(id)
    if not categoria:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Categoría no encontrada"
        )
    return categoria


@router.put(
    "/{id}", response_model=schema.CategoriaRead, status_code=status.HTTP_200_OK
)
def actualizar_categoria(categoria: schema.CategoriaCreate, id: int = Path(..., gt=0)):
    actualizada = categoria.actualizar_total(id, categoria)
    if not actualizada:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Categoría no encontrada"
        )
    return actualizada


@router.put(
    "/{id}/desactivar",
    response_model=schema.CategoriaRead,
    status_code=status.HTTP_200_OK,
)
def borrado_logico(id: int = Path(..., gt=0)):
    desactivada = categoria.desactivar(id)
    if not desactivada:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Categoría no encontrada"
        )
    return desactivada
 """