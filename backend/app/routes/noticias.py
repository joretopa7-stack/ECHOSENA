from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.config.database import get_db

from app.schemas.noticia import (
    NoticiaCreate,
    NoticiaUpdate,
    NoticiaResponse
)

from app.controllers import noticia


router = APIRouter(
    prefix="/api/noticias",
    tags=["Noticias"]
)


@router.get(
    "/",
    response_model=list[NoticiaResponse]
)
def listar_noticias(
    db: Session = Depends(get_db)
):
    return noticia.obtener_noticias(db)


@router.get(
    "/{id}",
    response_model=NoticiaResponse
)
def consultar_noticia(
    id: int,
    db: Session = Depends(get_db)
):
    resultado = noticia.obtener_noticia(
        db,
        id
    )

    if resultado is None:
        raise HTTPException(
            status_code=404,
            detail="Noticia no encontrada"
        )

    return resultado


@router.post(
    "/",
    response_model=NoticiaResponse,
    status_code=201
)
def crear_noticia(
    datos: NoticiaCreate,
    db: Session = Depends(get_db)
):
    return noticia.crear_noticia(
        db,
        datos
    )


@router.put(
    "/{id}",
    response_model=NoticiaResponse
)
def actualizar_noticia(
    id: int,
    datos: NoticiaUpdate,
    db: Session = Depends(get_db)
):
    resultado = noticia.actualizar_noticia(
        db,
        id,
        datos
    )

    if resultado is None:
        raise HTTPException(
            status_code=404,
            detail="Noticia no encontrada"
        )

    return resultado


@router.delete(
    "/{id}",
    response_model=NoticiaResponse
)
def eliminar_noticia(
    id: int,
    db: Session = Depends(get_db)
):
    resultado = noticia.eliminar_noticia(
        db,
        id
    )

    if resultado is None:
        raise HTTPException(
            status_code=404,
            detail="Noticia no encontrada"
        )

    return resultado