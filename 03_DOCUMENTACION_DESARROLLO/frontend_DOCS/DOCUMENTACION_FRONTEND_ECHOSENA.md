# Documentación técnica del frontend ECHOSENA

## Alcance

El frontend de ECHOSENA es una aplicación React 19 construida con Vite 7. Consume la API REST FastAPI existente mediante rutas `/api` y no contiene lógica de persistencia propia. El trabajo documentado aquí se limita a la interfaz y a su cliente HTTP.

## Arquitectura

```text
Usuario
  ↓
React + Vite
  ├── App.jsx: vistas, estado y flujos de usuario
  ├── services/api.js: cliente HTTP y sesión Bearer
  ├── styles.css: sistema visual responsive
  └── public/: logotipo y manifest de rutas
  ↓
FastAPI existente
  ↓
MySQL existente
```

## Estructura relevante

- `src/App.jsx`: página única, navegación por anclas, noticias, autenticación, aportes, multimedia, moderación, comentarios y reportes.
- `src/services/api.js`: funciones de lectura/escritura, manejo de token y errores.
- `src/main.jsx`: punto de entrada React.
- `src/styles.css`: paleta, componentes, estados, formularios, modal y responsive.
- `public/echosena-logo.jpg`: logotipo oficial recibido.
- `public/manus-routes.json`: declaración de rutas/secciones para herramientas de preview.
- `.env.example`: `VITE_API_URL`, por defecto `/api`.

## Rutas y roles

La aplicación utiliza una página única con estas secciones: inicio, noticias, mis aportes, enviar noticia, cola de revisión y criterios. Los enlaces con hash son secciones del documento; no son rutas FastAPI.

- Visitante: noticias publicadas, búsqueda, filtro, detalle, medios públicos.
- Usuario: registro, login/logout, creación de noticia pendiente, multimedia, comentarios y reportes.
- Administrador: cola de revisión, medios privados autorizados, publicación/rechazo con motivo y resumen protegido de verificaciones/evidencias.

La interfaz no otorga permisos. FastAPI sigue siendo la autoridad de autenticación y autorización.

## Endpoints consumidos

Se mantienen los servicios existentes para `/auth/login`, `/usuarios/`, `/noticias/`, `/categorias/` y `/medios-noticia`. Se agregaron:

- `GET /api/comentarios/noticia/{id}`
- `POST /api/comentarios/`
- `POST /api/reportes/`
- `GET /api/verificaciones/`
- `GET /api/evidencias/`

Los endpoints de verificaciones y evidencias son administrativos según el backend actual.

## Manejo de sesión y archivos

La sesión se conserva en `sessionStorage` bajo `echosena.session`. Cuando existe `access_token`, el cliente agrega `Authorization: Bearer`. Los medios se envían como `FormData`, se leen como `Blob` y se convierten en URLs temporales revocadas al desmontar componentes.

La UI valida de forma preventiva JPEG/JPG, PNG, WebP, MP4 y WebM con los límites definidos por el proyecto. El servidor valida nuevamente tipo, firma, tamaño, propiedad y permisos.

## Instalación y ejecución

```bash
cd frontend
npm ci
npm run dev
```

Vite usa el proxy configurado hacia `http://127.0.0.1:8000`. Para una URL diferente, crear `.env` a partir de `.env.example` y definir `VITE_API_URL`. El backend y su base deben configurarse por separado siguiendo su documentación; este documento no modifica esos componentes.

## Compilación y pruebas

```bash
npm run build
```

En la actualización del 2026-11-24 el build terminó correctamente con Vite 7.3.6 y 30 módulos transformados. No se ejecutó una prueba E2E de navegador ni un flujo autenticado con datos reales en esta fase.

## Limitaciones conocidas

- No se ejecutó despliegue externo.
- No se verificó una escritura real de comentario/reporte con una cuenta de prueba.
- No se verificó una sesión Administrador real para los resúmenes administrativos.
- La UI usa `sessionStorage`; el endurecimiento de sesión, CSP y cookies HttpOnly queda pendiente para una decisión de producción.
- La auditoría npm reportó dos vulnerabilidades altas; actualizar dependencias requiere autorización separada.
- El almacenamiento multimedia local no se considera durable para producción.
