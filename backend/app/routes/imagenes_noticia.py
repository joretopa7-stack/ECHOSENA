from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.config.database import get_db

from app.schemas.imagen_noticia import (
    ImagenNoticiaCreate,
    ImagenNoticiaResponse
)

from app.controllers import imagen_noticia


router = APIRouter(
    prefix="/api/imagenes-noticia",
    tags=["Imágenes de Noticias"]
)


@router.get(
    "/noticia/{noticia_id}",
    response_model=list[ImagenNoticiaResponse]
)
def listar_imagenes_por_noticia(
    noticia_id: int,
    db: Session = Depends(get_db)
):
    return imagen_noticia.obtener_imagenes_por_noticia(
        db,
        noticia_id
    )


@router.get(
    "/{id}",
    response_model=ImagenNoticiaResponse
)
def consultar_imagen(
    id: int,
    db: Session = Depends(get_db)
):
    resultado = imagen_noticia.obtener_imagen(
        db,
        id
    )

    if resultado is None:
        raise HTTPException(
            status_code=404,
            detail="Imagen no encontrada"
        )

    return resultado


@router.post(
    "/",
    response_model=ImagenNoticiaResponse,
    status_code=201
)
def crear_imagen(
    datos: ImagenNoticiaCreate,
    db: Session = Depends(get_db)
):
    return imagen_noticia.crear_imagen(
        db,
        datos
    )


@router.delete(
    "/{id}",
    response_model=ImagenNoticiaResponse
)
def eliminar_imagen(
    id: int,
    db: Session = Depends(get_db)
):
    resultado = imagen_noticia.eliminar_imagen(
        db,
        id
    )

    if resultado is None:
        raise HTTPException(
            status_code=404,
            detail="Imagen no encontrada"
        )

    return resultado