from datetime import datetime

from pydantic import BaseModel, ConfigDict


class EvidenciaCreate(BaseModel):
    verificacion_id: int
    nombre: str
    descripcion: str | None = None
    url: str | None = None


class EvidenciaUpdate(BaseModel):
    nombre: str | None = None
    descripcion: str | None = None
    url: str | None = None


class EvidenciaResponse(BaseModel):
    id: int
    verificacion_id: int
    nombre: str
    descripcion: str | None = None
    url: str | None = None
    fecha_registro: datetime | None = None

    model_config = ConfigDict(
        from_attributes=True
    )