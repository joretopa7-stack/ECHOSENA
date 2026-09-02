from sqlalchemy.orm import Session

from app.models.verificacion import Verificacion
from app.schemas.verificacion import (
    VerificacionCreate,
    VerificacionUpdate
)


def obtener_verificaciones(db: Session):
    return db.query(Verificacion).all()


def obtener_verificacion(
    db: Session,
    verificacion_id: int
):
    return db.query(Verificacion).filter(
        Verificacion.id == verificacion_id
    ).first()


def crear_verificacion(
    db: Session,
    datos: VerificacionCreate
):
    verificacion = Verificacion(
        noticia_id=datos.noticia_id,
        usuario_id=datos.usuario_id,
        estado=datos.estado,
        observaciones=datos.observaciones
    )

    db.add(verificacion)
    db.commit()
    db.refresh(verificacion)

    return verificacion


def actualizar_verificacion(
    db: Session,
    verificacion_id: int,
    datos: VerificacionUpdate
):
    verificacion = obtener_verificacion(
        db,
        verificacion_id
    )

    if verificacion is None:
        return None

    datos_actualizados = datos.model_dump(
        exclude_unset=True
    )

    for campo, valor in datos_actualizados.items():
        setattr(verificacion, campo, valor)

    db.commit()
    db.refresh(verificacion)

    return verificacion


def eliminar_verificacion(
    db: Session,
    verificacion_id: int
):
    verificacion = obtener_verificacion(
        db,
        verificacion_id
    )

    if verificacion is None:
        return None

    db.delete(verificacion)
    db.commit()

    return verificacion