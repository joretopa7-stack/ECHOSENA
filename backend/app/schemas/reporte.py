from datetime import datetime

from pydantic import BaseModel, ConfigDict


class ReporteCreate(BaseModel):
    noticia_id: int
    usuario_id: int | None = None
    motivo: str


class ReporteUpdate(BaseModel):
    estado: str | None = None
    


class ReporteResponse(BaseModel):
    id: int
    noticia_id: int
    usuario_id: int | None = None
    motivo: str
    estado: str
    fecha_reporte: datetime | None = None

    model_config = ConfigDict(
        from_attributes=True
    )