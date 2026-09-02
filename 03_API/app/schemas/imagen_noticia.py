# Importa datetime para los campos de fecha
from datetime import datetime

# Importa BaseModel y ConfigDict para crear los schemas
from pydantic import BaseModel, ConfigDict


# ==========================================
# SCHEMA PARA CREAR UNA IMAGEN
# ==========================================
class ImagenNoticiaCreate(BaseModel):

    # ID de la noticia a la que pertenece la imagen
    noticia_id: int

    # Nombre original del archivo
    nombre_archivo: str

    # Ruta donde se encuentra almacenada
    ruta_archivo: str

    # Tipo MIME del archivo
    tipo_mime: str

    # Tamaño del archivo en bytes
    tamano: int


# ==========================================
# SCHEMA PARA DEVOLVER UNA IMAGEN
# ==========================================
class ImagenNoticiaResponse(BaseModel):

    # Identificador de la imagen
    id: int

    # ID de la noticia relacionada
    noticia_id: int

    # Nombre del archivo
    nombre_archivo: str

    # Ruta del archivo
    ruta_archivo: str

    # Tipo MIME
    tipo_mime: str

    # Tamaño del archivo
    tamano: int

    # Fecha de subida
    fecha_subida: datetime | None = None

    # Permite convertir objetos SQLAlchemy en este schema
    model_config = ConfigDict(
        from_attributes=True
    )