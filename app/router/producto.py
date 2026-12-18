from fastapi import APIRouter, Depends, HTTPException, Path, Query, status
from typing import List
from sqlmodel import Session

from app.core.database import get_session
from app.service import producto as services
from app.schema import producto
    

router = APIRouter(prefix="/productos", tags=["Productos"])


@router.post(
    "/", response_model=producto.ProductoRead, status_code=status.HTTP_201_CREATED
)
def alta_producto(producto: producto.ProductoCreate, session: Session = Depends(get_session)):
    return services.crear(producto, session)


# (Extra) LISTAR PRODUCTOS
@router.get(
    "/", response_model=List[producto.ProductoRead], status_code=status.HTTP_200_OK
)
def listar_productos(skip: int = Query(0, ge=0), limit: int = Query(10, le=50), session: Session = Depends(get_session)):
    return services.obtener_todos(skip, limit, session)


# ---------------------------------------------------------
# DETALLE DE PRODUCTO
# Método: GET | Endpoint: /productos/{id} | Estado: 200 OK
# ---------------------------------------------------------
@router.get(
    "/{id}", response_model=producto.ProductoRead, status_code=status.HTTP_200_OK
)
def detalle_producto(id: int = Path(..., gt=0), session: Session = Depends(get_session)):
    producto = services.obtener_por_id(id, session)
    if not producto:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Producto no encontrado"
        )
    return producto

@router.put(
    "/{id}", response_model=producto.ProductoRead, status_code=status.HTTP_200_OK
)
def actualizar_producto(producto: producto.ProductoCreate, id: int = Path(..., gt=0), session: Session = Depends(get_session)):
    # Usamos ProductoCreate porque es un reemplazo total (exige todos los campos)
    actualizado = services.actualizar_total(id, producto, session)
    if not actualizado:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Producto no encontrado"
        )
    return actualizado

@router.delete(
    "/{id}",
    response_model=producto.ProductoRead,
    status_code=status.HTTP_200_OK,
)
def borrado_logico(id: int = Path(..., gt=0), session: Session = Depends(get_session)):
    desactivado = services.desactivar(id, session)
    if not desactivado:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Producto no encontrado"
        )
    return desactivado

@router.get(
    "/{id}/stock",
    response_model=producto.ProductoStockResponse,
    status_code=status.HTTP_200_OK,
)
@router.get("/{id}/stock", response_model=producto.ProductoStockResponse)
def consultar_stock(id: int = Path(..., gt=0), session: Session = Depends(get_session)):
    resultado = services.obtener_estado_stock(id, session)  # Llamada al servicio
    if not resultado:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Producto no encontrado"
        )
    return resultado  # El router solo devuelve el resultado
