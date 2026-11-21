# Importa BaseModel para crear los schemas
from pydantic import BaseModel


# ==========================================
# SCHEMA PARA CREAR UNA VERIFICACIÓN
# ==========================================
class VerificacionCreate(BaseModel):

    # ID de la noticia que se va a verificar
    noticia_id: int

    # ID del usuario que realiza la verificación
    usuario_id: int

    # Estado inicial de la verificación
    estado: str = "PENDIENTE"

    # Observaciones de la verificación
    observaciones: str | None = None


# ==========================================
# SCHEMA PARA ACTUALIZAR UNA VERIFICACIÓN
# ==========================================
class VerificacionUpdate(BaseModel):

    # Estado actualizado de la verificación
    estado: str | None = None

    # Observaciones actualizadas
    observaciones: str | None = None


# ==========================================
# SCHEMA PARA RESPONDER UNA VERIFICACIÓN
# ==========================================
class VerificacionResponse(BaseModel):

    # Identificador de la verificación
    id: int

    # ID de la noticia verificada
    noticia_id: int

    # ID del usuario que realizó la verificación
    usuario_id: int

    # Estado de la verificación
    estado: str

    # Observaciones de la verificación
    observaciones: str | None = None

    # Fecha de la verificación
    fecha_verificacion: object | None = None

    # Permite convertir objetos SQLAlchemy en este schema
    class Config:
        from_attributes = True