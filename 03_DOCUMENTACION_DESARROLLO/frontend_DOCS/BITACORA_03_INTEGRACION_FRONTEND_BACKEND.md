# Bitácora 03 — Integración frontend-backend

- **Versión de trabajo:** frontend actualizado sobre la copia recibida
- **Entorno:** sandbox; revisión de contrato y compilación local
- **Objetivo:** conectar las nuevas vistas frontend con endpoints FastAPI existentes sin modificar el servidor ni la base de datos.
- **Autorización:** desarrollo frontend autorizado el 2026-11-24.

## Servicios agregados en `frontend/src/services/api.js`

Se mantuvo el cliente `request()` existente, incluyendo el token Bearer de `sessionStorage`, serialización JSON, envío de `FormData`, respuesta Blob y normalización de errores HTTP. Se agregaron únicamente estas funciones:

| Servicio | Método y ruta | Uso |
|---|---|---|
| `obtenerComentariosPorNoticia` | `GET /api/comentarios/noticia/{id}` | Cargar comentarios de una noticia publicada. |
| `crearComentario` | `POST /api/comentarios/` | Enviar un comentario autenticado. |
| `crearReporte` | `POST /api/reportes/` | Enviar un reporte autenticado. |
| `obtenerVerificaciones` | `GET /api/verificaciones/` | Resumen protegido para Administrador. |
| `obtenerEvidencias` | `GET /api/evidencias/` | Resumen protegido para Administrador. |

El resto de servicios existentes para login, registro, noticias, categorías, estados y medios se conservó.

## Flujo de autenticación y permisos

La interfaz reutiliza la sesión existente en `sessionStorage` y añade el encabezado `Authorization: Bearer` cuando existe un token. El registro público no incluye campo de rol y por tanto no ofrece crear Administradores. Los controles visuales se condicionan al usuario autenticado, pero no sustituyen la autorización de FastAPI.

Los comentarios y reportes se presentan para usuarios autenticados. Las verificaciones y evidencias se consultan solo cuando la sesión local tiene rol de Administrador; si el servidor rechaza la solicitud, la interfaz muestra el error y no inventa datos.

## Gestión de noticias y multimedia preservada

Se conservaron los flujos existentes:

- `GET /api/noticias/` y `GET /api/noticias/{id}`.
- `GET /api/categorias/`.
- `POST /api/noticias/` con categoría, título y contenido.
- `POST /api/medios-noticia` con multipart.
- `GET /api/medios-noticia/noticia/{id}` y lectura Blob de archivos autorizados.
- `PATCH /api/medios-noticia/{id}/portada`.
- `PATCH /api/noticias/{id}/estado` para publicación o rechazo.

La interfaz continúa mostrando errores HTTP, estados de carga, estados vacíos y confirmaciones. No se modificaron esquemas, rutas, controladores, modelos, migraciones, tablas ni registros.

## Manejo de errores y validaciones

Los formularios validan campos requeridos en el navegador como apoyo de experiencia. El backend sigue siendo la autoridad final. Se conservan los límites multimedia definidos en la documentación v5 y se muestran los mensajes de rechazo del API, incluyendo 401, 403, 404, 409 y errores de validación cuando llegan como `detail`.

## Resultados reales y límites

- La inspección estática confirmó que las cinco rutas nuevas existen en el backend incluido en la copia.
- No se pudo afirmar una prueba real de escritura de comentarios/reportes porque no se ejecutó un backend autenticado con cuentas de prueba en esta fase.
- No se modificó backend ni base de datos.
- La integración con MySQL y el flujo autenticado completo quedan pendientes de ejecutar en un ambiente de prueba autorizado.
