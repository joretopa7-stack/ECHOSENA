# Importa APIRouter, Depends y HTTPException para definir los endpoints
from fastapi import APIRouter, Depends, HTTPException

# Importa la sesión de SQLAlchemy
from sqlalchemy.orm import Session

# Importa la dependencia de conexión a la base de datos
from app.config.database import get_db

# Importa los schemas correspondientes a reportes
from app.schemas.reporte import (
    ReporteCreate,
    ReporteUpdate,
    ReporteResponse
)

# Importa el controller de reportes
from app.controllers import reporte


# Crea el router de reportes
router = APIRouter(
    prefix="/api/reportes",
    tags=["Reportes"]
)


# ==========================================
# LISTAR TODOS LOS REPORTES
# ==========================================
@router.get(
    "/",
    response_model=list[ReporteResponse]
)
def listar_reportes(
    db: Session = Depends(get_db)
):
    return reporte.obtener_reportes(db)


# ==========================================
# BUSCAR UN REPORTE POR ID
# ==========================================
@router.get(
    "/{id}",
    response_model=ReporteResponse
)
def consultar_reporte(
    id: int,
    db: Session = Depends(get_db)
):
    resultado = reporte.obtener_reporte(
        db,
        id
    )

    if resultado is None:
        raise HTTPException(
            status_code=404,
            detail="Reporte no encontrado"
        )

    return resultado


# ==========================================
# CREAR UN REPORTE
# ==========================================
@router.post(
    "/",
    response_model=ReporteResponse,
    status_code=201
)
def crear_reporte(
    datos: ReporteCreate,
    db: Session = Depends(get_db)
):
    return reporte.crear_reporte(
        db,
        datos
    )


# ==========================================
# ACTUALIZAR UN REPORTE
# ==========================================
@router.put(
    "/{id}",
    response_model=ReporteResponse
)
def actualizar_reporte(
    id: int,
    datos: ReporteUpdate,
    db: Session = Depends(get_db)
):
    resultado = reporte.actualizar_reporte(
        db,
        id,
        datos
    )

    if resultado is None:
        raise HTTPException(
            status_code=404,
            detail="Reporte no encontrado"
        )

    return resultado


# ==========================================
# ELIMINAR UN REPORTE
# ==========================================
@router.delete(
    "/{id}",
    response_model=ReporteResponse
)
def eliminar_reporte(
    id: int,
    db: Session = Depends(get_db)
):
    resultado = reporte.eliminar_reporte(
        db,
        id
    )

    if resultado is None:
        raise HTTPException(
            status_code=404,
            detail="Reporte no encontrado"
        )

    return resultado