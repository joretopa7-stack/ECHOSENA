# Bitácora 04 — Pruebas y validación final del frontend

- **Versión de trabajo:** frontend actualizado sobre la copia recibida
- **Entorno:** sandbox de desarrollo
- **Objetivo:** comprobar que la actualización frontend instala sus dependencias y compila, y separar lo verificado de lo pendiente.
- **Autorización:** comprobaciones frontend incluidas en el alcance aprobado.

## Comprobación ejecutada

Desde `frontend/` se ejecutó:

```bash
npm ci
npm run build
```

Resultado observado:

- `npm ci`: completado; se instalaron 90 paquetes desde el lockfile.
- Auditoría npm: reportó 2 vulnerabilidades de severidad alta. No se ejecutó `npm audit fix` porque actualizar dependencias no formaba parte de esta autorización.
- `npm run build`: aprobado.
- Vite utilizado por el build: `7.3.6`.
- Módulos transformados: `30`.
- Salida generada: `dist/index.html`, CSS y JavaScript compilados.

El directorio temporal `dist/` no forma parte del entregable fuente y debe excluirse antes de distribuir el proyecto.

## Validaciones estáticas realizadas

- Se comprobó la presencia de `frontend/public/echosena-logo.jpg`.
- Se comprobó la presencia y formato JSON de `frontend/public/manus-routes.json`.
- Se revisó que las llamadas nuevas apunten a rutas existentes en el backend incluido.
- Se confirmó que los cambios se limitaron a `frontend/` y a `03_DOCUMENTACION_DESARROLLO/frontend_DOCS/` y `06_DOCUMENTACION_DESPLIEGUE_FUNCIONAMIENTO/`.
- No se ejecutaron migraciones, seeds, borrados ni modificaciones de MySQL.

## Estado por funcionalidad

| Funcionalidad | Estado | Evidencia o límite |
|---|---|---|
| Compilación frontend | Probada | `npm run build` aprobado en esta copia. |
| Identidad visual oficial | Implementada | Archivo JPG copiado y usado en cabecera. |
| Navegación por secciones | Implementada | `App.jsx` y `manus-routes.json`. |
| Noticias y categorías | Implementada previamente y preservada | Contrato revisado; no se hizo E2E nuevo. |
| Login/registro/logout | Implementada previamente y preservada | No se autenticó una cuenta real en esta fase. |
| Multimedia | Implementada previamente y preservada | No se cargaron archivos reales en esta fase. |
| Comentarios | Implementada en cliente | Requiere backend autenticado para prueba funcional. |
| Reportes | Implementada en cliente | Requiere backend autenticado para prueba funcional. |
| Resumen de verificaciones/evidencias | Implementado en cliente | Requiere cuenta Administrador para comprobar respuesta. |
| Responsive | Estilos implementados | No se realizó captura o recorrido interactivo de navegador. |
| Backend y base de datos | Sin cambios | No se modificaron archivos ni datos. |
| Despliegue | Pendiente | No autorizado ni ejecutado. |

## Errores y advertencias

La instalación informó 2 vulnerabilidades altas de npm. Quedan pendientes de decisión y no se corrigieron automáticamente para evitar cambios de dependencias fuera del alcance. También aparece una notificación de actualización mayor de npm; no se aplicó.

No se observaron errores de compilación.

## Estado final

**Parcialmente validado:** el frontend actualizado compila y contiene las interfaces y servicios autorizados. La prueba interactiva en navegador, la autenticación real, las escrituras contra FastAPI/MySQL, la reproducción de archivos reales y el despliegue permanecen no verificados.
