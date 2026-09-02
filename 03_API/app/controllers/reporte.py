# Importa la sesión de SQLAlchemy
from sqlalchemy.orm import Session

# Importa el modelo de reporte
from app.models.reporte import Reporte

# Importa los schemas de reporte
from app.schemas.reporte import ReporteCreate, ReporteUpdate


# Obtiene todos los reportes
def obtener_reportes(db: Session):
    return db.query(Reporte).all()


# Obtiene un reporte mediante su identificador
def obtener_reporte(
    db: Session,
    reporte_id: int
):
    return db.query(Reporte).filter(
        Reporte.id == reporte_id
    ).first()


# Crea un nuevo reporte
def crear_reporte(
    db: Session,
    datos: ReporteCreate
):
    reporte = Reporte(
        noticia_id=datos.noticia_id,
        usuario_id=datos.usuario_id,
        motivo=datos.motivo
    )

    db.add(reporte)
    db.commit()
    db.refresh(reporte)

    return reporte


# Actualiza un reporte existente
def actualizar_reporte(
    db: Session,
    reporte_id: int,
    datos: ReporteUpdate
):
    reporte = obtener_reporte(
        db,
        reporte_id
    )

    if reporte is None:
        return None

    datos_actualizados = datos.model_dump(
        exclude_unset=True
    )

    for campo, valor in datos_actualizados.items():
        setattr(reporte, campo, valor)

    db.commit()
    db.refresh(reporte)

    return reporte


# Elimina un reporte
def eliminar_reporte(
    db: Session,
    reporte_id: int
):
    reporte = obtener_reporte(
        db,
        reporte_id
    )

    if reporte is None:
        return None

    db.delete(reporte)
    db.commit()

    return reporte