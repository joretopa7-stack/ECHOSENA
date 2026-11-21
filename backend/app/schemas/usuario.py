from pydantic import BaseModel, ConfigDict


class UsuarioCreate(BaseModel):
    nombre: str
    correo: str
    password: str
    rol: str = "Usuario"


class UsuarioUpdate(BaseModel):
    nombre: str | None = None
    correo: str | None = None
    password: str | None = None
    rol: str | None = None


class UsuarioResponse(BaseModel):
    id: int
    nombre: str
    correo: str
    rol: str

    model_config = ConfigDict(
        from_attributes=True
    )