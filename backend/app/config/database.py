import os
from pathlib import Path

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from dotenv import load_dotenv


# Ruta de la carpeta raíz de la API:
# 03_API/
BASE_DIR = Path(__file__).resolve().parents[2]

# Carga específicamente:
# 03_API/.env
load_dotenv(BASE_DIR / ".env")


# Obtiene la URL de conexión
DATABASE_URL = os.getenv("DATABASE_URL")


# Crea el motor de conexión con MySQL
engine = create_engine(
    DATABASE_URL,
    echo=True
)


# Crea la fábrica de sesiones
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)


# Base de los modelos
Base = declarative_base()


# Dependencia de base de datos
def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()