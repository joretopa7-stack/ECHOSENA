# EchoSena — Frontend React integrado

Este frontend toma el diseño visual de EchoSena y lo conecta con la API FastAPI que corre en `03_API`.

## Estructura recomendada

```text
ECHOSENA/
├── 03_API/              # Backend FastAPI
└── frontend/             # Esta carpeta
    ├── src/
    │   ├── services/api.js
    │   ├── App.jsx
    │   ├── main.jsx
    │   └── styles.css
    ├── index.html
    ├── vite.config.js
    ├── package.json
    └── .env.example
```

## Conexión con FastAPI

El frontend consume:

- `GET /api/noticias/`
- `GET /api/noticias/{id}`
- `GET /api/categorias/`
- `GET /api/imagenes-noticia/noticia/{id}`

Vite redirige automáticamente `/api` hacia `http://127.0.0.1:8000` durante el desarrollo.

## Ejecutar

### Terminal 1 — Backend

```powershell
cd .\03_API\
.\.venv\Scripts\activate
uvicorn app.main:app --reload
```

### Terminal 2 — Frontend

Desde la carpeta `frontend`:

```powershell
npm install
npm run dev
```

Después abre la dirección que muestre Vite, normalmente `http://localhost:5173`.

Swagger del backend: `http://127.0.0.1:8000/docs`.

## Importante

El frontend no reemplaza el backend ni la base de datos. Solo presenta los datos reales de la API. Si la API no está encendida, la interfaz mostrará un mensaje de conexión.
