# Importa las herramientas necesarias de FastAPI
from fastapi import APIRouter, Depends, HTTPException

# Importa la sesión de SQLAlchemy
from sqlalchemy.orm import Session

# Importa la dependencia de conexión a la base de datos
from app.config.database import get_db

# Importa los schemas de categorías
from app.schemas.categoria import (
    CategoriaCreate,
    CategoriaUpdate,
    CategoriaResponse
)

# Importa el controller de categorías
from app.controllers import categoria


# Crea el router correspondiente a categorías
router = APIRouter(
    prefix="/api/categorias",
    tags=["Categorías"]
)


# ==========================================
# LISTAR TODAS LAS CATEGORÍAS
# ==========================================
@router.get(
    "/",
    response_model=list[CategoriaResponse]
)
def listar_categorias(
    db: Session = Depends(get_db)
):
    return categoria.obtener_categorias(db)


# ==========================================
# BUSCAR UNA CATEGORÍA POR ID
# ==========================================
@router.get(
    "/{id}",
    response_model=CategoriaResponse
)
def consultar_categoria(
    id: int,
    db: Session = Depends(get_db)
):
    resultado = categoria.obtener_categoria(
        db,
        id
    )

    if resultado is None:
        raise HTTPException(
            status_code=404,
            detail="Categoría no encontrada"
        )

    return resultado


# ==========================================
# CREAR UNA CATEGORÍA
# ==========================================
@router.post(
    "/",
    response_model=CategoriaResponse,
    status_code=201
)
def crear_categoria(
    datos: CategoriaCreate,
    db: Session = Depends(get_db)
):
    return categoria.crear_categoria(
        db,
        datos
    )


# ==========================================
# ACTUALIZAR UNA CATEGORÍA
# ==========================================
@router.put(
    "/{id}",
    response_model=CategoriaResponse
)
def actualizar_categoria(
    id: int,
    datos: CategoriaUpdate,
    db: Session = Depends(get_db)
):
    resultado = categoria.actualizar_categoria(
        db,
        id,
        datos
    )

    if resultado is None:
        raise HTTPException(
            status_code=404,
            detail="Categoría no encontrada"
        )

    return resultado


# ==========================================
# ELIMINAR UNA CATEGORÍA
# ==========================================
@router.delete(
    "/{id}",
    response_model=CategoriaResponse
)
def eliminar_categoria(
    id: int,
    db: Session = Depends(get_db)
):
    resultado = categoria.eliminar_categoria(
        db,
        id
    )

    if resultado is None:
        raise HTTPException(
            status_code=404,
            detail="Categoría no encontrada"
        )

    return resultado