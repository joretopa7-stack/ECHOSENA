# Importa las herramientas necesarias de FastAPI
from fastapi import APIRouter, Depends, HTTPException

# Importa la sesión de SQLAlchemy
from sqlalchemy.orm import Session

# Importa la conexión a la base de datos
from app.config.database import get_db

# Importa los schemas de usuario
from app.schemas.usuario import (
    UsuarioCreate,
    UsuarioUpdate,
    UsuarioResponse
)

# Importa el controller de usuarios
from app.controllers import usuario


# Crea el router correspondiente a usuarios
router = APIRouter(
    prefix="/api/usuarios",
    tags=["Usuarios"]
)


# ==========================================
# LISTAR TODOS LOS USUARIOS
# ==========================================
@router.get(
    "/",
    response_model=list[UsuarioResponse]
)
def listar_usuarios(
    db: Session = Depends(get_db)
):
    return usuario.obtener_usuarios(db)


# ==========================================
# BUSCAR UN USUARIO POR ID
# ==========================================
@router.get(
    "/{id}",
    response_model=UsuarioResponse
)
def consultar_usuario(
    id: int,
    db: Session = Depends(get_db)
):
    resultado = usuario.obtener_usuario(
        db,
        id
    )

    if resultado is None:
        raise HTTPException(
            status_code=404,
            detail="Usuario no encontrado"
        )

    return resultado


# ==========================================
# CREAR UN USUARIO
# ==========================================
@router.post(
    "/",
    response_model=UsuarioResponse,
    status_code=201
)
def crear_usuario(
    datos: UsuarioCreate,
    db: Session = Depends(get_db)
):
    return usuario.crear_usuario(
        db,
        datos
    )


# ==========================================
# ACTUALIZAR UN USUARIO
# ==========================================
@router.put(
    "/{id}",
    response_model=UsuarioResponse
)
def actualizar_usuario(
    id: int,
    datos: UsuarioUpdate,
    db: Session = Depends(get_db)
):
    resultado = usuario.actualizar_usuario(
        db,
        id,
        datos
    )

    if resultado is None:
        raise HTTPException(
            status_code=404,
            detail="Usuario no encontrado"
        )

    return resultado


# ==========================================
# ELIMINAR UN USUARIO
# ==========================================
@router.delete(
    "/{id}",
    response_model=UsuarioResponse
)
def eliminar_usuario(
    id: int,
    db: Session = Depends(get_db)
):
    resultado = usuario.eliminar_usuario(
        db,
        id
    )

    if resultado is None:
        raise HTTPException(
            status_code=404,
            detail="Usuario no encontrado"
        )

    return resultado