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
    if service.existe_codigo(proveedor.codigo, session=session):
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"Ya existe un proveedor con el código {proveedor.codigo}",
        )
    service_proveedor = service.crear(proveedor, session)
    return service_proveedor


@router.get(
    "/", response_model=List[ProveedorRead], status_code=status.HTTP_200_OK
)
def listar_proveedores(skip: int = Query(0, ge=0), limit: int = Query(10, ge=1, le=50), activo: bool | None = Query(None), session: Session = Depends(get_session)):
    return service.obtener_todos(skip, limit, activo, session)


@router.get(
    "/{id}", response_model=ProveedorRead, status_code=status.HTTP_200_OK
)
def obtener_proveedor(id: int = Path(..., gt=0), session: Session = Depends(get_session)):
    proveedor = service.obtener_por_id(id, session)
    if proveedor is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Proveedor no encontrado"
        )
    return proveedor

@router.put(
    "/{id}", response_model=ProveedorRead, status_code=status.HTTP_200_OK
)
def actualizar_proveedor(proveedor: ProveedorCreate, id: int = Path(..., gt=0), session: Session = Depends(get_session)):
    if service.obtener_por_id(id, session) is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Proveedor no encontrado"
        )
    if service.existe_codigo(proveedor.codigo, excluir_id=id, session=session):
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"Ya existe un proveedor con el código {proveedor.codigo}",
        )
    return service.actualizar_total(id, proveedor, session)

@router.delete("/{id}", response_model=ProveedorRead, status_code=status.HTTP_200_OK)
def borrado_logico(id: int = Path(..., gt=0), session: Session = Depends(get_session)):
    proveedor = service.obtener_por_id(id, session)
    if proveedor is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Proveedor no encontrado"
        )
    if not proveedor.activo:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="El proveedor ya está desactivado",
        )
    return service.desactivar(id, session)
