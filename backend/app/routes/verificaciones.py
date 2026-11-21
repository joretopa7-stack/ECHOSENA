# Importa las herramientas necesarias de FastAPI
from fastapi import APIRouter, Depends, HTTPException

# Importa la sesión de SQLAlchemy
from sqlalchemy.orm import Session

# Importa la conexión a la base de datos
from app.config.database import get_db

# Importa los schemas de verificaciones
from app.schemas.verificacion import (
    VerificacionCreate,
    VerificacionUpdate,
    VerificacionResponse
)

# Importa el controller de verificaciones
from app.controllers import verificacion


# Crea el router correspondiente a verificaciones
router = APIRouter(
    prefix="/api/verificaciones",
    tags=["Verificaciones"]
)


# ==========================================
# LISTAR TODAS LAS VERIFICACIONES
# ==========================================
@router.get(
    "/",
    response_model=list[VerificacionResponse]
)
def listar_verificaciones(
    db: Session = Depends(get_db)
):
    return verificacion.obtener_verificaciones(db)


# ==========================================
# BUSCAR UNA VERIFICACIÓN POR ID
# ==========================================
@router.get(
    "/{id}",
    response_model=VerificacionResponse
)
def consultar_verificacion(
    id: int,
    db: Session = Depends(get_db)
):
    resultado = verificacion.obtener_verificacion(
        db,
        id
    )

    if resultado is None:
        raise HTTPException(
            status_code=404,
            detail="Verificación no encontrada"
        )

    return resultado


# ==========================================
# CREAR UNA VERIFICACIÓN
# ==========================================
@router.post(
    "/",
    response_model=VerificacionResponse,
    status_code=201
)
def crear_verificacion(
    datos: VerificacionCreate,
    db: Session = Depends(get_db)
):
    return verificacion.crear_verificacion(
        db,
        datos
    )


# ==========================================
# ACTUALIZAR UNA VERIFICACIÓN
# ==========================================
@router.put(
    "/{id}",
    response_model=VerificacionResponse
)
def actualizar_verificacion(
    id: int,
    datos: VerificacionUpdate,
    db: Session = Depends(get_db)
):
    resultado = verificacion.actualizar_verificacion(
        db,
        id,
        datos
    )

    if resultado is None:
        raise HTTPException(
            status_code=404,
            detail="Verificación no encontrada"
        )

    return resultado


# ==========================================
# ELIMINAR UNA VERIFICACIÓN
# ==========================================
@router.delete(
    "/{id}",
    response_model=VerificacionResponse
)
def eliminar_verificacion(
    id: int,
    db: Session = Depends(get_db)
):
    resultado = verificacion.eliminar_verificacion(
        db,
        id
    )

    if resultado is None:
        raise HTTPException(
            status_code=404,
            detail="Verificación no encontrada"
        )

    return resultado