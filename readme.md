ECHOSENA — PAQUETE DE TRABAJO ACTUALIZADO

LEER EN ESTE ORDEN
1. 00_DOCUMENTACION/PLAN_INTEGRAL_TRABAJO_ECHOSENA.md
2. 00_DOCUMENTACION/ESTADO_AUDITORIA_Y_PENDIENTES.md
3. 00_DOCUMENTACION/PLAN_PRUEBAS_AUTOMATIZADAS.md
4. INFORME_RECONCILIACION_ECHOSENA.docx (informe de reconciliación incluido en la raíz del ZIP)

ALCANCE TÉCNICO ACORDADO
- Frontend existente: React + Vite + JavaScript (se conserva).
- Backend: Python + FastAPI.
- Base de datos: MySQL.
- ORM: SQLAlchemy; driver: PyMySQL; validación: Pydantic.
- Seguridad prevista: JWT + bcrypt, pendiente de implementar/verificar contra requisitos.
- Servidor: Uvicorn; documentación API: Swagger/OpenAPI.
- Pruebas: Pytest + FastAPI TestClient/HTTPX + Coverage.py.

IMPORTANTE
Este paquete actualiza la documentación y añade el plan acordado. No modifica la lógica del código fuente ni afirma que los defectos estén corregidos. Los tres archivos de pruebas backend identificados en la auditoría estaban vacíos; la suite automatizada es trabajo pendiente y entregable obligatorio.

La configuración de conexión MySQL debe unificarse antes de ejecutar el proyecto. No copiar secretos reales a `.env.example` ni al repositorio. Consultar el plan para la secuencia de trabajo de seis días, criterios de aceptación y evidencias requeridas.

---

EchoSena API

Sobre el proyecto

EchoSena es una API backend para gestionar noticias y apoyar su proceso de verificación.

El proyecto busca resolver el problema de la circulación y gestión de información que puede ser falsa o no verificada, permitiendo registrar noticias, reportes, verificaciones y evidencias relacionadas. La API organiza estos datos y sus relaciones para facilitar su consulta, actualización y control.

La aplicación está desarrollada con FastAPI, SQLAlchemy y MySQL.

Estructura

La API se encuentra en:

03_API/

Principales módulos:

app/
├── config/
├── controllers/
├── models/
├── routes/
├── schemas/
└── main.py

Los recursos principales son:

Usuarios
Categorías
Noticias
Imágenes de noticias
Comentarios
Reportes
Verificaciones
Evidencias

Instalación

1. Entrar a 03_API

Desde la carpeta del proyecto:

cd .\03_API\

2. Crear el entorno virtual

El entorno debe crearse dentro de 03_API y llamarse exactamente:

.venv

Crear:

python -m venv .venv

3. Activar .venv

En cada nueva terminal:

.\.venv\Scripts\activate

Debe aparecer:

(.venv)

4. Instalar dependencias

pip install fastapi uvicorn sqlalchemy pymysql python-dotenv pydantic pydantic-settings python-jose passlib bcrypt python-multipart pytest httpx email-validator

Configuración

Debe existir un archivo:

03_API/.env

Ejemplo:

DB_HOST=localhost
DB_PORT=3306
DB_NAME=echosena_db
DB_USER=root
DB_PASSWORD=

JWT_SECRET=echosena_secret_key
JWT_ALGORITHM=HS256

API_HOST=127.0.0.1
API_PORT=8000

La API utiliza la base de datos:

echosena_db

EJECUTAR LA API

Con la terminal ubicada en 03_API y .venv activado:

uvicorn app.main:app --reload

También puede utilizarse:

python -m uvicorn app.main:app --reload

La API queda disponible en:

http://127.0.0.1:8000

Documentación Swagger:

http://127.0.0.1:8000/docs



Flujo de datos

Para probar las relaciones entre recursos, se recomienda:

Usuario
  ↓
Noticia ← Categoría
  ↓
├── Imagen
├── Comentario
├── Reporte
└── Verificación
       ↓
    Evidencia

Por ejemplo, para crear una evidencia primero debe existir una verificación y utilizar su id como verificacion_id.

Estados

Verificaciones

Los estados aceptados son exactamente:

Pendiente
Rechazada
Aceptada
Falsa
Corregida

Deben escribirse respetando mayúsculas y minúsculas.

Reportes

Los estados aceptados son:

Pendiente
Aceptado
Rechazado

También deben escribirse exactamente de esa forma.

estado y motivo son campos diferentes: estado indica la situación del reporte y motivo explica por qué fue realizado.

Pruebas

Para ejecutar las pruebas que lleguen a encontrarse escribir en la terminal:

pytest

Reiniciar IDs para pruebas

Si una tabla está vacía y se desea reiniciar su AUTO_INCREMENT en MySQL se debe utilizar el siguiente código:

ALTER TABLE usuarios AUTO_INCREMENT = 1;
ALTER TABLE categorias AUTO_INCREMENT = 1;
ALTER TABLE noticias AUTO_INCREMENT = 1;
ALTER TABLE imagenes_noticia AUTO_INCREMENT = 1;
ALTER TABLE comentarios AUTO_INCREMENT = 1;
ALTER TABLE reportes AUTO_INCREMENT = 1;
ALTER TABLE verificaciones AUTO_INCREMENT = 1;
ALTER TABLE evidencias AUTO_INCREMENT = 1;

Inicio rápido

cd .\03_API\
python -m venv .venv
.\.venv\Scripts\activate
pip install fastapi uvicorn sqlalchemy pymysql python-dotenv pydantic pydantic-settings python-jose passlib bcrypt python-multipart pytest httpx email-validator
uvicorn app.main:app --reload

Después abrir:

http://127.0.0.1:8000/docs