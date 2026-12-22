from typing import List

from fastapi import APIRouter, HTTPException, Path, Query, status
from fastapi.params import Depends
from sqlmodel import Session
from app.core.database import get_session
from app.service import proveedor as service
from app.schema.proveedor import ProveedorRead, ProveedorCreate 

router = APIRouter(prefix="/proveedores", tags=["Proveedores"])


@router.post(
    "/", response_model=ProveedorRead, status_code=status.HTTP_201_CREATED
)
def alta_proveedor(proveedor: ProveedorCreate, session: Session = Depends(get_session)):
    try:
        return service.crear(proveedor, session=session)
    except service.YaExisteProveedorException as e:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(e)
        )


@router.get(
    "/", response_model=List[ProveedorRead], status_code=status.HTTP_200_OK
)
def listar_proveedores(skip: int = Query(0, ge=0), limit: int = Query(10, ge=1, le=50), activo: bool | None = Query(None), session: Session = Depends(get_session)):
    return service.obtener_todos(skip, limit, activo, session)


@router.get(
    "/{id}", response_model=ProveedorRead, status_code=status.HTTP_200_OK
)
def obtener_proveedor(id: int = Path(..., gt=0), session: Session = Depends(get_session)):
    try:
        return service.obtener_por_id(id, session=session)
    except service.NoExisteProveedorException as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail=str(e)
        )

@router.put(
    "/{id}", response_model=ProveedorRead, status_code=status.HTTP_200_OK
)
def actualizar_proveedor(proveedor: ProveedorCreate, id: int = Path(..., gt=0), session: Session = Depends(get_session)):
    try:
        return service.actualizar_total(id, proveedor, session)
    except service.NoExisteProveedorException as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail=str(e)
        )
    except service.YaExisteProveedorException as e:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT, detail=str(e)
        )

@router.delete("/{id}", response_model=ProveedorRead, status_code=status.HTTP_200_OK)
def borrado_logico(id: int = Path(..., gt=0), session: Session = Depends(get_session)):
    try:
        return service.desactivar(id, session)
    except service.NoExisteProveedorException as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail=str(e)
        )
    except service.YaExisteProveedorException as e:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT, detail=str(e)
        )
