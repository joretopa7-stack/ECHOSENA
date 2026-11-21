from datetime import datetime

from pydantic import BaseModel, ConfigDict


class NoticiaCreate(BaseModel):
    usuario_id: int
    categoria_id: int
    titulo: str
    contenido: str


class NoticiaUpdate(BaseModel):
    usuario_id: int | None = None
    categoria_id: int | None = None
    titulo: str | None = None
    contenido: str | None = None
    estado: str | None = None
    fecha_publicacion: datetime | None = None


class NoticiaResponse(BaseModel):
    id: int
    usuario_id: int
    categoria_id: int
    titulo: str
    contenido: str
    estado: str
    fecha_creacion: datetime | None = None
    fecha_publicacion: datetime | None = None

    model_config = ConfigDict(
        from_attributes=True
    )