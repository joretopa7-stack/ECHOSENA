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
│   ├── Requisitos funcionales
│   ├── Reglas de negocio
│   ├── Lista de funcionalidades
│   └── Diagnóstico inicial
│
├── 02_MODELOS/
│   ├── MER.png
│   ├── MR.png
│   ├── Diagramas de caso de uso
│   └── Diccionario de datos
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

Crear el archivo `.env` tomando como referencia `.env.example` y configurar las credenciales locales. No publicar contraseñas ni claves reales.

**Importante — configuración pendiente de unificación:** el código de conexión (`app/config/database.py`) obtiene `DATABASE_URL`, mientras que `backend/.env.example` presenta variables separadas (`DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_USER` y `DB_PASSWORD`). Esta diferencia debe resolverse antes de considerar reproducible la conexión a MySQL. No se debe asumir que basta con copiar el archivo de ejemplo.

El archivo de dependencias disponible se llama `requeriments.txt` y está guardado en UTF-16. Antes de instalarlo con pip, debe normalizarse a UTF-8 y verificarse su contenido. No se ha certificado aquí una instalación limpia de dependencias.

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

La carpeta `backend/tests/` contiene archivos de prueba para usuarios, noticias y comentarios. En el estado del repositorio revisado, esos archivos están vacíos.

Por tanto, **la existencia de la carpeta de pruebas no representa una suite automatizada funcional ni evidencia de cobertura**. Es necesario implementar los casos, preparar los datos de prueba y ejecutarlos en un entorno controlado.

Comando previsto para ejecutar pruebas una vez implementadas:

```bash
pytest
```

## 11. Estado y consideraciones actuales

Este repositorio se encuentra en desarrollo. Antes de considerar el sistema listo para aceptación o despliegue, se deben verificar, entre otros, los siguientes puntos:

- Unificar la configuración de conexión a MySQL.
- Normalizar y validar el archivo de dependencias del backend.
- Completar las pruebas automatizadas y generar evidencia de ejecución.
- Verificar los flujos completos entre frontend, API y base de datos.
- Validar los controles de autenticación y autorización que exijan los requisitos.
- Completar los datos iniciales cuando sean necesarios.
- Documentar los procedimientos de instalación, respaldo, restauración y despliegue.

No se debe interpretar la documentación, los nombres de módulos o la estructura de carpetas como prueba de que una funcionalidad está terminada.

## 12. Documentación complementaria

- `01_ANÁLISIS_INICIAL/`: requisitos, reglas de negocio y análisis inicial.
- `02_MODELOS/`: modelos de datos, diagramas y diccionario de datos.
- `03_DOCUMENTACION/`: espacio organizado para documentación técnica por componente.
- `04_MACKUPS/`: espacio destinado a maquetas y recursos de diseño.
- `.agents/skills/`: habilidades especializadas para apoyar tareas de desarrollo con agentes compatibles.

## 13. Identidad visual

La presentación de este README toma como referencia el uso del blanco como fondo predominante y el verde institucional SENA (`#39A900`) como color de acento, de acuerdo con el Manual de Identidad Visual SENA 2024.

El logosímbolo se muestra como referencia visual externa y no debe deformarse, recolorearse ni alterarse. Para usos institucionales formales, debe consultarse y utilizarse el recurso vigente publicado por el SENA.

**Manual de Identidad Visual SENA 2024:**  
https://www.sena.edu.co/es-co/Documents/MANUAL_IDENTIDAD_VISUAL_SENA_2024.pdf

---

<div align="center">

**ECHOSENA · Proyecto formativo**

Desarrollo de software · Gestión de noticias · Verificación de información

</div>
