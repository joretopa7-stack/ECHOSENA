<div align="center">

<img src="https://upload.wikimedia.org/wikipedia/commons/8/83/Sena_Colombia_logo.svg" alt="Logosímbolo SENA" width="112">

# EchoSena

### Plataforma web para la gestión de noticias y verificación de información

**Proyecto formativo — SENA**

[![Python](https://img.shields.io/badge/Python-FastAPI-39A900?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![React](https://img.shields.io/badge/Frontend-React-39A900?style=flat-square&logo=react&logoColor=white)](https://react.dev/)
[![Vite](https://img.shields.io/badge/Build-Vite-646CFF?style=flat-square&logo=vite&logoColor=white)](https://vite.dev/)
[![MySQL](https://img.shields.io/badge/Database-MySQL-00758F?style=flat-square&logo=mysql&logoColor=white)](https://www.mysql.com/)
[![Estado](https://img.shields.io/badge/Estado-En%20desarrollo-39A900?style=flat-square)]()

</div>

---

## 1. Acerca del proyecto

**EchoSena** es un proyecto de aplicación web orientado a la gestión de noticias y al proceso de verificación de información. Su propósito es organizar la publicación y consulta de noticias, así como los elementos relacionados con su revisión: reportes, verificaciones y evidencias.

La solución está organizada como una aplicación cliente-servidor:

- **Frontend:** interfaz web desarrollada con React y Vite.
- **Backend:** API REST desarrollada con Python y FastAPI.
- **Persistencia:** base de datos MySQL, con acceso mediante SQLAlchemy y PyMySQL.

> **Nota:** EchoSena es un proyecto formativo. Este repositorio no representa por sí mismo un producto oficial del SENA ni implica que la entidad respalde o certifique la aplicación.

## 2. Objetivos

- Centralizar la gestión de noticias y sus datos relacionados.
- Organizar la información por categorías.
- Permitir la gestión de comentarios e imágenes asociados a noticias.
- Gestionar reportes, verificaciones y evidencias.
- Proporcionar una API para la comunicación entre la interfaz web y la base de datos.

## 3. Funcionalidades y recursos contemplados

La API registra routers para los siguientes recursos:

| Recurso | Propósito |
|---|---|
| Usuarios | Gestión de información de usuarios. |
| Categorías | Organización de noticias por categorías. |
| Noticias | Gestión de publicaciones y sus datos. |
| Imágenes de noticias | Gestión de imágenes asociadas a publicaciones. |
| Comentarios | Gestión de comentarios relacionados con noticias. |
| Reportes | Registro y seguimiento de reportes. |
| Verificaciones | Gestión del proceso y resultado de verificación. |
| Evidencias | Registro de evidencias asociadas a verificaciones. |

La presencia de un módulo o ruta en el código no significa que toda su funcionalidad esté terminada o validada. El estado de implementación debe comprobarse mediante pruebas y criterios de aceptación.

## 4. Tecnologías

| Componente | Tecnología |
|---|---|
| Interfaz web | React 19 |
| Herramienta de desarrollo y construcción | Vite 7 |
| Lenguaje del frontend | JavaScript |
| Cliente HTTP | Axios |
| Backend | Python |
| Framework de API | FastAPI |
| ORM | SQLAlchemy |
| Controlador MySQL | PyMySQL |
| Validación y configuración | Pydantic / pydantic-settings |
| Servidor ASGI | Uvicorn |
| Migraciones | Alembic (estructura inicial presente) |
| Pruebas | Pytest / HTTPX (estructura presente; pruebas pendientes de completar) |
| Base de datos | MySQL |

## 5. Arquitectura general

```text
┌───────────────────────────────┐
│          USUARIO              │
└───────────────┬───────────────┘
                │
                ▼
┌───────────────────────────────┐
│       FRONTEND                │
│       React + Vite             │
│                               │
│  Interfaz / componentes       │
│  Servicios HTTP (Axios)       │
└───────────────┬───────────────┘
                │ HTTP / API REST
                ▼
┌───────────────────────────────┐
│          BACKEND              │
│          FastAPI              │
│                               │
│  Routes → Controllers         │
│          → Schemas / Models   │
│          → Configuración DB   │
└───────────────┬───────────────┘
                │ SQLAlchemy
                ▼
┌───────────────────────────────┐
│          MySQL                │
│                               │
│  Usuarios, noticias,          │
│  categorías, reportes,        │
│  verificaciones y evidencias  │
└───────────────────────────────┘
```

## 6. Estructura del repositorio

```text
ECHOSENA/
│
├── 01_ANÁLISIS_INICIAL/
│   ├── PDF_RECIBIDOS/
│   └── PDF_CONVERSIONES_FUENTES/
│
├── 02_MODELOS/
│   ├── PDF_RECIBIDOS/
│   └── PDF_CONVERSIONES_FUENTES/
│
├── FUENTES_ORIGINALES/
│   ├── 01_ANÁLISIS_INICIAL/ (DOCX/XLSX/JPEG preservados)
│   └── 02_MODELOS/ (XLSX/PNG preservados)
│
├── backend/
│   ├── app/
│   │   ├── config/
│   │   ├── controllers/
│   │   ├── models/
│   │   ├── routes/
│   │   ├── schemas/
│   │   └── main.py
│   ├── alembic/
│   ├── tests/
│   ├── .env.example
│   ├── alembic.ini
│   └── requeriments.txt
│
├── database/
│   ├── schema.sql
│   └── seed.sql
│
├── frontend/
│   ├── src/
│   │   ├── services/
│   │   ├── App.jsx
│   │   ├── main.jsx
│   │   └── styles.css
│   ├── .env.example
│   ├── index.html
│   ├── package.json
│   └── vite.config.js
│
├── 03_DOCUMENTACION/
│   ├── frontend_DOCS/
│   ├── backend_DOCS/
│   ├── database_DOCS/
│   └── test_DOCS/
│
├── 04_MACKUPS/
│
├── .agents/
│   └── skills/
│
├── .AGENTS.md
├── .gitignore
├── DOCUMENTOS_Y_VIGENCIA.md
├── VALIDACION_Y_PENDIENTES.md
└── README.md
```

## 7. Requisitos previos

Antes de ejecutar el proyecto, se requiere disponer de:

- Python 3.
- Node.js y npm.
- MySQL Server.
- Git.
- Un gestor de base de datos MySQL, si se desea administrar la base de datos mediante interfaz gráfica.

Las versiones exactas deben validarse con los archivos de dependencias y el entorno de desarrollo utilizado.

## 8. Configuración y ejecución local

### 8.1. Obtener el proyecto

```bash
git clone <URL_DEL_REPOSITORIO>
cd ECHOSENA
```

### 8.2. Preparar la base de datos

1. Iniciar el servidor MySQL.
2. Crear la base de datos que se utilizará en el entorno local.
3. Ejecutar el script `database/schema.sql`.
4. Revisar `database/seed.sql`; actualmente está vacío, por lo que no proporciona datos iniciales.

Ejemplo de creación:

```sql
CREATE DATABASE echosena_db
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;
```

### 8.3. Configurar y ejecutar el backend

Entrar al directorio:

```bash
cd backend
```

Crear un entorno virtual:

```bash
python -m venv .venv
```

Activarlo en Linux:

```bash
source .venv/bin/activate
```

Activarlo en Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Crear `backend/.env` tomando como referencia `backend/.env.example`. La configuración carga ese archivo desde `backend/`, independientemente del directorio desde el que se inicie la API. No publicar contraseñas ni claves reales.

Para la conexión use **una** de estas formas:

1. **Variables separadas (recomendado):** `DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_USER` y `DB_PASSWORD`.
2. **URL completa:** `DATABASE_URL=mysql+pymysql://usuario:contraseña_codificada@host:3306/base_de_datos`.

Si se definen ambas, `DATABASE_URL` tiene prioridad. Al usar URL completa, codifique en URL los caracteres reservados de usuario o contraseña. `DB_ECHO` controla el registro de consultas SQL y queda desactivado por defecto.

Para comprobar la configuración sin conectarse ni modificar la base de datos, desde `backend/` ejecute:

```bash
python -c "from app.config.database import engine; print(engine.dialect.name, engine.url.render_as_string(hide_password=True))"
```

El resultado debe indicar el dialecto MySQL y ocultar la contraseña. Esta comprobación solo valida la configuración local. Para comprobar conectividad real, MySQL debe estar en ejecución y configurado; el proyecto no modifica el esquema automáticamente.

El archivo estándar `backend/requirements.txt` está en UTF-8 y puede instalarse con `pip install -r requirements.txt`. Se conserva `backend/requeriments.txt` como archivo legado de la entrega fuente; estaba guardado en UTF-16LE y no debe usarse para una instalación nueva.

Una vez resuelta la configuración y las dependencias, desde `backend/` se puede iniciar la API con:

```bash
uvicorn app.main:app --reload
```

La dirección y el puerto deben corresponder a la configuración local.

### 8.4. Configurar y ejecutar el frontend

Abrir otra terminal y entrar al directorio:

```bash
cd frontend
```

Instalar dependencias:

```bash
npm install
```

Crear el archivo `.env` a partir de `.env.example` si se requiere ajustar la URL de la API.

Iniciar el servidor de desarrollo:

```bash
npm run dev
```

Vite mostrará en la terminal la dirección local de la interfaz.

## 9. Documentación de la API

La aplicación FastAPI define el título **EchoSena API** y la versión **1.0.0**.

Cuando el backend esté ejecutándose, la documentación interactiva de Swagger normalmente estará disponible en:

```text
http://127.0.0.1:8000/docs
```

La especificación OpenAPI también puede consultarse en:

```text
http://127.0.0.1:8000/openapi.json
```

Estas direcciones corresponden a la configuración local habitual; pueden cambiar si se modifica el host o el puerto.

## 10. Pruebas y calidad

La suite `backend/tests/` incluye seis pruebas de configuración DB/seguridad y cinco pruebas de integración con FastAPI/SQLite en memoria. Las pruebas de integración cubren registro con bcrypt, login/JWT, rol asignado por servidor, controles administrativos, visibilidad de noticias, autoría de comentarios y contrato de imágenes.

Para ejecutar la suite desde `backend/`:

```bash
PYTHONPATH=. pytest -q
```

La última ejecución en el sandbox terminó con **11 pruebas aprobadas**. Usa SQLite desechable para los flujos de API; no acredita conectividad, DDL ni persistencia en MySQL.

## 11. Estado y consideraciones actuales

Este repositorio se encuentra en desarrollo. El registro almacena contraseñas con bcrypt; el login emite JWT; el alta pública asigna el rol Usuario; y las rutas protegidas verifican identidad y rol en el backend. La regla implementada conserva solamente Usuario y Administrador. Antes de considerar el sistema listo para aceptación o despliegue, aún se deben verificar, entre otros, los siguientes puntos:

- Probar la migración y la persistencia en una instancia MySQL de prueba; MySQL no estuvo disponible en el sandbox.
- Completar pruebas de CRUD de reportes, categorías, verificaciones, evidencias e imágenes; la suite actual no cubre todos los flujos.
- Implementar y probar la carga/servicio seguro de archivos de imagen; el endpoint actual administra metadatos/rutas.
- Completar autenticación en la interfaz React: el cliente actual consulta recursos públicos y no incluye formularios de login/administración.
- Definir el procedimiento aprobado para crear la primera cuenta Administrador; el autorregistro no permite asignar ese rol.
- Completar los datos iniciales cuando sean necesarios.
- Documentar los procedimientos de instalación, respaldo, restauración y despliegue.

No se debe interpretar la documentación, los nombres de módulos o la estructura de carpetas como prueba de que una funcionalidad está terminada.

## 11.1. Autoridad documental y discrepancias pendientes

Las carpetas `01_ANÁLISIS_INICIAL/` y `02_MODELOS/` contienen únicamente PDFs organizados en `PDF_RECIBIDOS/` y `PDF_CONVERSIONES_FUENTES/`. Los 11 DOCX/XLSX/JPEG/PNG originales se preservan sin modificar en `FUENTES_ORIGINALES/`. El PDF recibido `01_ANÁLISIS_INICIAL/PDF_RECIBIDOS/REQUISITOS_FUNCIONALES_ECHOSENA_SIN_LOGIN.pdf` se declara vigente en su contenido y reemplaza el alcance anterior «Sin Autenticación», pese a conservar “SIN_LOGIN” en el nombre. `01_ANÁLISIS_INICIAL/PDF_RECIBIDOS/Reglas_de_Negocio_ECHOSENA.pdf` describe las reglas del esquema actual: RN-02 limita los roles a Usuario y Administrador, RN-03 asigna Usuario por defecto en el registro público y RN-22 documenta controles CRUD pendientes en la revisión.

Los requisitos y reglas identificados como anteriores/no vigentes son antecedentes. La lista de funcionalidades, el taller, la imagen de referencia, los diagramas, el diccionario, el MER y el MR no declaran por sí solos vigencia formal. Hay discrepancias de actores/roles y estados, entre ellas Verificador frente a Usuario/Administrador y `PUBLICADA` frente a `PUBLICADO`. Los archivos con sufijo `_DESDE_DOCX_ORIGINAL`, `_DESDE_XLSX_ORIGINAL` o `_DESDE_IMAGEN_ORIGINAL` son conversiones de la fuente y no reemplazan los PDFs recibidos; se conservaron ambas procedencias porque la paginación o el contenido pueden diferir.

Antes de alterar requisitos, esquema o comportamiento, siguen pendientes las decisiones sobre el rol Verificador, la semántica y visibilidad de `REPORTADO`, borrado en cascada, múltiples verificaciones y reportes anónimos. Esta edición solo convierte y organiza documentos; no modificó el código. El índice detallado está en [`DOCUMENTOS_Y_VIGENCIA.md`](DOCUMENTOS_Y_VIGENCIA.md); pruebas y límites están en [`VALIDACION_Y_PENDIENTES.md`](VALIDACION_Y_PENDIENTES.md).

## 12. Correcciones y evidencia de validación de la copia aislada

Los cambios de seguridad y rutas de esta versión se hicieron en una copia aislada del ZIP vigente. El ZIP fuente original no fue modificado. Se añadieron autenticación JWT, hash bcrypt, autorregistro con rol Usuario forzado, perfil propio, autorización administrativa para CRUD de usuarios/categorías/reportes/verificaciones/evidencias, y controles de propiedad para noticias, comentarios e imágenes. Las noticias públicas se filtran a estado `PUBLICADO`; la moderación registra motivo de rechazo. Los comentarios tienen router independiente y el `usuario_id` se toma del token, no del cuerpo enviado por el cliente.

Se corrigió el default de reportes para coincidir con los valores de su ENUM. Para bases existentes se incluye `database/migrations/20261122_01_noticias_reportes.sql`; es una migración manual, no se ejecutó aquí y requiere respaldo/revisión antes de aplicarse. Para una base nueva, usar `database/schema.sql`.

**Revalidado en staging v3:** 11 pruebas Pytest aprobadas con SQLite en memoria (una advertencia no bloqueante de deprecación Starlette/httpx), compilación Python y build de producción Vite aprobados. La organización PDF v3 no modifica código ni esquema; los archivos heredados se compararon con v2. También se había registrado un smoke HTTP 200 de `/`, `/docs` y `/openapi.json` con URL MySQL ficticia (sin conexión MySQL). **No comprobado:** conexión o persistencia MySQL, aplicación de la migración, carga/descarga real de imágenes, pruebas de todos los CRUD ni despliegue.

Para iniciar backend, configure `backend/.env` con credenciales de una base de prueba y reemplace `JWT_SECRET` por un secreto aleatorio privado de al menos 32 bytes. La configuración rechaza claves más cortas y el marcador de ejemplo. Nunca use el marcador del `.env.example` en producción ni comparta el archivo `.env`.

## 13. Documentación complementaria

- `01_ANÁLISIS_INICIAL/`: PDFs recibidos y exportaciones etiquetadas desde las fuentes originales.
- `02_MODELOS/`: PDFs recibidos y exportaciones etiquetadas de los modelos/diccionario.
- `FUENTES_ORIGINALES/`: DOCX/XLSX/JPEG/PNG editables y de referencia preservados; esta carpeta no sustituye las referencias PDF recibidas.
- `03_DOCUMENTACION/`: espacio organizado para documentación técnica por componente.
- `04_MACKUPS/`: espacio destinado a maquetas y recursos de diseño.
- `.agents/skills/`: habilidades especializadas para apoyar tareas de desarrollo con agentes compatibles.

## 14. Identidad visual

La presentación de este README toma como referencia el uso del blanco como fondo predominante y el verde institucional SENA (`#39A900`) como color de acento, de acuerdo con el Manual de Identidad Visual SENA 2024.

El logosímbolo se muestra como referencia visual externa y no debe deformarse, recolorearse ni alterarse. Para usos institucionales formales, debe consultarse y utilizarse el recurso vigente publicado por el SENA.

**Manual de Identidad Visual SENA 2024:**  
https://www.sena.edu.co/es-co/Documents/MANUAL_IDENTIDAD_VISUAL_SENA_2024.pdf

---

<div align="center">

**ECHOSENA · Proyecto formativo**

Desarrollo de software · Gestión de noticias · Verificación de información

</div>
