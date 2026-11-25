# Bitácora 01 — Análisis y diseño del frontend

- **Versión de trabajo:** copia extraída de `ECHOSENA-logica-y-funcionalidades(1).zip`
- **Entorno:** sandbox de desarrollo; inspección estática de archivos
- **Objetivo:** auditar el frontend existente, comprobar el contrato disponible del backend y definir un rediseño limitado al cliente React/Vite.
- **Autorización:** la persona usuaria autorizó el 2026-11-24 el desarrollo del frontend y las bitácoras, sin modificar backend, base de datos, dependencias ni realizar despliegues.

## Estado inicial

El frontend existente usa React 19, Vite 7 y JavaScript. La interfaz tenía como puntos principales `frontend/src/App.jsx`, `frontend/src/services/api.js`, `frontend/src/main.jsx` y `frontend/src/styles.css`. Ya existían login, registro público como Usuario, consulta de noticias, categorías, creación de noticias pendientes, carga multimedia, selección de portada y revisión administrativa básica.

La interfaz no incluía todavía una experiencia visible para comentarios y reportes, ni un resumen administrativo de verificaciones y evidencias. La marca mostrada en la cabecera era tipográfica y no utilizaba el logotipo oficial recibido.

## Contrato y restricciones observadas

Se revisaron las rutas FastAPI existentes de usuarios, autenticación, categorías, noticias, medios, comentarios, reportes, verificaciones y evidencias. Se confirmó que el backend ya ofrece:

- Noticias públicas para visitantes y noticias privadas para autor/Administrador según autorización.
- Registro público que crea únicamente el rol `Usuario`.
- Publicación o rechazo administrativo, con motivo obligatorio para rechazar.
- Comentarios sobre noticias publicadas para usuarios autenticados.
- Reportes para usuarios autenticados.
- Listados administrativos protegidos de verificaciones y evidencias.

No se modificaron esos archivos ni se inventaron rutas nuevas.

## Identidad visual y decisiones de diseño

Se conservó la estética editorial existente, pero se incorporó el archivo oficial `frontend/public/echosena-logo.jpg`. La interfaz mantiene verde institucional, verde oscuro, blanco, gris claro y tinta oscura. La mascota y el logotipo se muestran sin deformar en la cabecera.

Las decisiones principales fueron:

1. Mantener la página única con navegación por secciones para no sustituir una estructura que ya funciona.
2. Mantener los límites multimedia definidos por el proyecto: cinco imágenes de hasta 5 MiB y un video de hasta 50 MiB.
3. Añadir participación únicamente en el detalle de noticias publicadas.
4. Mostrar el resumen de verificaciones/evidencias únicamente en la sección del Administrador y dejar que el backend siga siendo la autoridad de permisos.
5. Mantener mensajes diferenciados para carga, error, vacío y éxito.
6. Mantener el cliente HTTP existente basado en `fetch`, sin instalar Axios ni duplicar clientes.

## Archivos inspeccionados

- `.AGENTS.md` y los ocho `SKILL.md` del repositorio.
- `frontend/package.json`, `package-lock.json`, `.env.example`, `vite.config.js` y `README.md`.
- `frontend/src/App.jsx`, `src/services/api.js`, `src/main.jsx` y `src/styles.css`.
- Rutas y esquemas FastAPI relacionados con la integración.
- `DOCUMENTOS_Y_VIGENCIA.md` y documentación v5 de multimedia.

## Resultado

El diseño quedó definido como una ampliación incremental del frontend existente. No se aprobó ni ejecutó ningún cambio de backend, base de datos, migración, despliegue o actualización de versiones.
