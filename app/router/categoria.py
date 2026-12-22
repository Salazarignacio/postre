from fastapi import APIRouter, HTTPException, Path, Query, status, Depends
from typing import List
from app.service import categoria as service
from app.schema import categoria as schema
from app.core.database import get_session
from sqlmodel import Session
from app.service.categoria import CategoriaNoEncontrada, CategoriaYaExiste

router = APIRouter(prefix="/categorias", tags=["Categorías"])


@router.post(
    "/", response_model=schema.CategoriaRead, status_code=status.HTTP_201_CREATED
)
def alta_categoria(categoria: schema.CategoriaCreate, session: Session = Depends(get_session)):
    try:
        return service.crear(categoria, session=session)
    except CategoriaYaExiste as e:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(e)
        )

@router.get(
    "/{id}", response_model=schema.CategoriaRead, status_code=status.HTTP_200_OK
)
def detalle_categoria(id: int = Path(..., gt=0), session: Session = Depends(get_session)):
    try:
         return service.obtener_por_id(id, session=session)
    except CategoriaNoEncontrada as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )

@router.get(
    "/", response_model=List[schema.CategoriaRead], status_code=status.HTTP_200_OK
)
def listar_categorias(skip: int = Query(0, ge=0), limit: int = Query(10, le=50), session: Session = Depends(get_session)):
    return service.obtener_todas(skip, limit, session)


@router.put(
    "/{id}", response_model=schema.CategoriaRead, status_code=status.HTTP_200_OK
)
def actualizar_categoria(categoria: schema.CategoriaCreate, id: int = Path(..., gt=0), session: Session = Depends(get_session)):
       try:
           return service.actualizar_total(id, categoria, session=session)
       except CategoriaNoEncontrada as e:
           raise HTTPException(
               status_code=status.HTTP_404_NOT_FOUND,
               detail=str(e)
            )
       except CategoriaYaExiste as e:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail=str(e)
            )
        
        
@router.delete("/{id}", response_model=schema.CategoriaRead, status_code=status.HTTP_200_OK)
def desactivar_categoria(id: int = Path(..., gt=0), session: Session = Depends(get_session)):
        try:
            return service.desactivar(id, session=session)
        except CategoriaNoEncontrada as e:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=str(e)
            )



