from datetime import datetime

from pydantic import BaseModel, ConfigDict


class ImagenNoticiaCreate(BaseModel):
    noticia_id: int
    nombre_archivo: str
    ruta_archivo: str
    tipo_mime: str
    tamano: int


class ImagenNoticiaResponse(BaseModel):
    id: int
    noticia_id: int
    nombre_archivo: str
    ruta_archivo: str
    tipo_mime: str
    tamano: int
    fecha_subida: datetime | None = None

    model_config = ConfigDict(
        from_attributes=True
    )