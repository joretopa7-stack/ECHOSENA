from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routes import (
    auth,
    usuarios,
    categoria,
    noticias,
    imagenes_noticia,
    medios_noticia,
    comentarios,
    reportes,
    verificaciones,
    evidencias
)


app = FastAPI(
    title="EchoSena API",
    description="API para la gestión de noticias y verificación de información",
    version="1.0.0"
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(usuarios.router)
app.include_router(categoria.router)
app.include_router(noticias.router)
app.include_router(imagenes_noticia.router)
app.include_router(medios_noticia.router)
app.include_router(comentarios.router)
app.include_router(reportes.router)
app.include_router(verificaciones.router)
app.include_router(evidencias.router)


@app.get("/")
def inicio():
    return {
        "mensaje": "EchoSena API funcionando"
    }
