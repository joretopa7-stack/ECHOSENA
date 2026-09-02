# Importa APIRouter, Depends y HTTPException
from fastapi import APIRouter, Depends, HTTPException

# Importa la sesión de SQLAlchemy
from sqlalchemy.orm import Session

# Importa la conexión a la base de datos
from app.config.database import get_db

# Importa los schemas de evidencias
from app.schemas.evidencia import (
    EvidenciaCreate,
    EvidenciaUpdate,
    EvidenciaResponse
)

# Importa el controller de evidencias
from app.controllers import evidencia


# Crea el router correspondiente a evidencias
router = APIRouter(
    prefix="/api/evidencias",
    tags=["Evidencias"]
)


# ==========================================
# LISTAR EVIDENCIAS
# ==========================================
@router.get(
    "/",
    response_model=list[EvidenciaResponse]
)
def listar_evidencias(
    db: Session = Depends(get_db)
):
    return evidencia.obtener_evidencias(db)


# ==========================================
# BUSCAR EVIDENCIA POR ID
# ==========================================
@router.get(
    "/{id}",
    response_model=EvidenciaResponse
)
def consultar_evidencia(
    id: int,
    db: Session = Depends(get_db)
):
    resultado = evidencia.obtener_evidencia(
        db,
        id
    )

    if resultado is None:
        raise HTTPException(
            status_code=404,
            detail="Evidencia no encontrada"
        )

    return resultado


# ==========================================
# CREAR EVIDENCIA
# ==========================================
@router.post(
    "/",
    response_model=EvidenciaResponse,
    status_code=201
)
def crear_evidencia(
    datos: EvidenciaCreate,
    db: Session = Depends(get_db)
):
    return evidencia.crear_evidencia(
        db,
        datos
    )


# ==========================================
# ACTUALIZAR EVIDENCIA
# ==========================================
@router.put(
    "/{id}",
    response_model=EvidenciaResponse
)
def actualizar_evidencia(
    id: int,
    datos: EvidenciaUpdate,
    db: Session = Depends(get_db)
):
    resultado = evidencia.actualizar_evidencia(
        db,
        id,
        datos
    )

    if resultado is None:
        raise HTTPException(
            status_code=404,
            detail="Evidencia no encontrada"
        )

    return resultado


# ==========================================
# ELIMINAR EVIDENCIA
# ==========================================
@router.delete(
    "/{id}",
    response_model=EvidenciaResponse
)
def eliminar_evidencia(
    id: int,
    db: Session = Depends(get_db)
):
    resultado = evidencia.eliminar_evidencia(
        db,
        id
    )

    if resultado is None:
        raise HTTPException(
            status_code=404,
            detail="Evidencia no encontrada"
        )

    return resultado