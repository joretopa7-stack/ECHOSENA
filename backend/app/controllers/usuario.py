from sqlalchemy.orm import Session

from app.models.usuario import Usuario
from app.schemas.usuario import UsuarioCreate, UsuarioUpdate


def obtener_usuarios(db: Session):
    return db.query(Usuario).all()


def obtener_usuario(
    db: Session,
    usuario_id: int
):
    return db.query(Usuario).filter(
        Usuario.id == usuario_id
    ).first()


def crear_usuario(
    db: Session,
    datos: UsuarioCreate
):
    usuario = Usuario(
        nombre=datos.nombre,
        correo=datos.correo,
        password=datos.password,
        rol=datos.rol
    )

    db.add(usuario)
    db.commit()
    db.refresh(usuario)

    return usuario


def actualizar_usuario(
    db: Session,
    usuario_id: int,
    datos: UsuarioUpdate
):
    usuario = obtener_usuario(db, usuario_id)

    if usuario is None:
        return None

    datos_actualizados = datos.model_dump(
        exclude_unset=True
    )

    for campo, valor in datos_actualizados.items():
        setattr(usuario, campo, valor)

    db.commit()
    db.refresh(usuario)

    return usuario


def eliminar_usuario(
    db: Session,
    usuario_id: int
):
    usuario = obtener_usuario(db, usuario_id)

    if usuario is None:
        return None

    db.delete(usuario)
    db.commit()

    return usuario