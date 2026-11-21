# Importa la sesión de SQLAlchemy
from sqlalchemy.orm import Session

# Importa el modelo de evidencia
from app.models.evidencia import Evidencia

# Importa los schemas de evidencia
from app.schemas.evidencia import (
    EvidenciaCreate,
    EvidenciaUpdate
)


# ==========================================
# OBTENER TODAS LAS EVIDENCIAS
# ==========================================
def obtener_evidencias(
    db: Session
):
    return db.query(Evidencia).all()


# ==========================================
# OBTENER UNA EVIDENCIA POR ID
# ==========================================
def obtener_evidencia(
    db: Session,
    evidencia_id: int
):
    return db.query(Evidencia).filter(
        Evidencia.id == evidencia_id
    ).first()


# ==========================================
# CREAR UNA EVIDENCIA
# ==========================================
def crear_evidencia(
    db: Session,
    datos: EvidenciaCreate
):
    evidencia = Evidencia(
        verificacion_id=datos.verificacion_id,
        nombre=datos.nombre,
        descripcion=datos.descripcion,
        url=datos.url
    )

    db.add(evidencia)
    db.commit()
    db.refresh(evidencia)

    return evidencia


# ==========================================
# ACTUALIZAR UNA EVIDENCIA
# ==========================================
def actualizar_evidencia(
    db: Session,
    evidencia_id: int,
    datos: EvidenciaUpdate
):
    evidencia = obtener_evidencia(
        db,
        evidencia_id
    )

    if evidencia is None:
        return None

    datos_actualizados = datos.model_dump(
        exclude_unset=True
    )

    for campo, valor in datos_actualizados.items():
        setattr(evidencia, campo, valor)

    db.commit()
    db.refresh(evidencia)

    return evidencia


# ==========================================
# ELIMINAR UNA EVIDENCIA
# ==========================================
def eliminar_evidencia(
    db: Session,
    evidencia_id: int
):
    evidencia = obtener_evidencia(
        db,
        evidencia_id
    )

    if evidencia is None:
        return None

    db.delete(evidencia)
    db.commit()

    return evidencia