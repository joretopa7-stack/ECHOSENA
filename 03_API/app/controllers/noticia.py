# Importa la sesión de SQLAlchemy
from sqlalchemy.orm import Session

# Importa el modelo de noticias
from app.models.noticia import Noticia

# Importa los schemas de noticias
from app.schemas.noticia import (
    NoticiaCreate,
    NoticiaUpdate
)


# ==========================================
# OBTENER TODAS LAS NOTICIAS
# ==========================================
def obtener_noticias(
    db: Session
):
    return db.query(Noticia).all()


# ==========================================
# OBTENER UNA NOTICIA POR ID
# ==========================================
def obtener_noticia(
    db: Session,
    noticia_id: int
):
    return db.query(Noticia).filter(
        Noticia.id == noticia_id
    ).first()


# ==========================================
# CREAR UNA NOTICIA
# ==========================================
def crear_noticia(
    db: Session,
    datos: NoticiaCreate
):
    noticia = Noticia(
        usuario_id=datos.usuario_id,
        categoria_id=datos.categoria_id,
        titulo=datos.titulo,
        contenido=datos.contenido
    )

    db.add(noticia)
    db.commit()
    db.refresh(noticia)

    return noticia


# ==========================================
# ACTUALIZAR UNA NOTICIA
# ==========================================
def actualizar_noticia(
    db: Session,
    noticia_id: int,
    datos: NoticiaUpdate
):
    noticia = obtener_noticia(
        db,
        noticia_id
    )

    if noticia is None:
        return None

    datos_actualizados = datos.model_dump(
        exclude_unset=True
    )

    for campo, valor in datos_actualizados.items():
        setattr(
            noticia,
            campo,
            valor
        )

    db.commit()
    db.refresh(noticia)

    return noticia


# ==========================================
# ELIMINAR UNA NOTICIA
# ==========================================
def eliminar_noticia(
    db: Session,
    noticia_id: int
):
    noticia = obtener_noticia(
        db,
        noticia_id
    )

    if noticia is None:
        return None

    db.delete(noticia)
    db.commit()

    return noticia