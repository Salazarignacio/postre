from fastapi import FastAPI
""" from app.modules.producto.routers import router as producto_router """
from app.router.categoria import categoria as categoria_router 
""" from app.modules.proveedor.routers import router as proveedor_router """
from app.core.database import create_db_and_tables

lifespan = create_db_and_tables()

def create_app() -> FastAPI:
    app = FastAPI(
        title="API Integradora - Unidad 1",
        description="Conceptos: Path, Query, Body, Pydantic, Errores.",
        version="1.0.0",
        lifespan=lifespan
    )
    
    """ app.include_router(producto_router) """
    app.include_router(categoria_router)
    """ app.include_router(proveedor_router) """
    
    return app

app = create_app()
