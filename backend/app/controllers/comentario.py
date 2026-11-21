from sqlalchemy.orm import Session

from app.models.imagen_noticia import ImagenNoticia
from app.schemas.imagen_noticia import ImagenNoticiaCreate


def obtener_imagenes_por_noticia(
    db: Session,
    noticia_id: int
):
    return db.query(ImagenNoticia).filter(
        ImagenNoticia.noticia_id == noticia_id
    ).all()


def obtener_imagen(
    db: Session,
    imagen_id: int
):
    return db.query(ImagenNoticia).filter(
        ImagenNoticia.id == imagen_id
    ).first()


def crear_imagen(
    db: Session,
    datos: ImagenNoticiaCreate
):
    imagen = ImagenNoticia(
        noticia_id=datos.noticia_id,
        nombre_archivo=datos.nombre_archivo,
        ruta_archivo=datos.ruta_archivo,
        tipo_mime=datos.tipo_mime,
        tamano=datos.tamano
    )

    db.add(imagen)
    db.commit()
    db.refresh(imagen)

    return imagen


def eliminar_imagen(
    db: Session,
    imagen_id: int
):
    imagen = obtener_imagen(
        db,
        imagen_id
    )

    if imagen is None:
        return None

    db.delete(imagen)
    db.commit()

    return imagen