# Plan de aseguramiento de calidad — EchoSena

**Versión:** 1.1  
**Fecha:** 9 de diciembre de 2026  
**Alcance:** entrega formativa de EchoSena

## Objetivo

Definir los estándares, métricas y herramientas que se utilizan para revisar la calidad de EchoSena antes de la sustentación y de una entrega interna.

## Estándares aplicados

- Código backend en Python con FastAPI, separación entre rutas, controladores, modelos, esquemas y configuración.
- Código frontend en React/Vite con componentes y servicios HTTP separados.
- API REST con respuestas HTTP coherentes, validación de entrada y mensajes de error comprensibles.
- Variables sensibles fuera del repositorio. Se incluyen únicamente archivos `.env.example`.
- Documentación en Markdown y documentos Office versionados, con fecha, alcance, evidencia y límites.
- No se presenta una revisión estática, una compilación o una prueba aislada como evidencia de funcionamiento completo.
- Las versiones anteriores y las fuentes originales se conservan para trazabilidad.

## Métricas monitoreadas

| Métrica | Cómo se obtiene | Criterio de revisión |
|---|---|---|
| Pruebas backend aprobadas | `pytest -q` | Registrar aprobadas, fallidas y advertencias. |
| Compilación Python | `python -m compileall -q backend/app backend/tests` | Sin errores de sintaxis. |
| Build frontend | `npm run build` | Build terminado sin errores. |
| Prueba E2E HTTP | `backend/tests/e2e_prueba_rapida.py` o equivalente del repositorio | Health, login y operaciones críticas respondidas. |
| Cobertura del checklist | `MATRIZ_CHECKLIST_12_CRITERIOS.md` | Cada criterio debe tener estado y evidencia. |
| Vulnerabilidades de dependencias | `npm audit` | Registrar hallazgos; no corregir dependencias fuera del alcance autorizado. |
| Trazabilidad documental | Revisión de enlaces, nombres, versiones y fechas | Sin referencias rotas ni afirmaciones sin evidencia. |

## Herramientas de análisis y verificación

- **Pytest:** pruebas automatizadas del backend y API.
- **Python compileall:** comprobación sintáctica del backend.
- **npm/Vite:** instalación reproducible mediante lockfile y compilación del frontend.
- **npm audit:** identificación de vulnerabilidades conocidas en dependencias npm.
- **HTTPX/TestClient:** pruebas de endpoints en el entorno de pruebas.
- **LibreOffice y herramientas PDF:** revisión y exportación de documentos cuando se requiere comprobar legibilidad.
- **Git/GitHub:** trazabilidad de versiones, issues y tablero Kanban del proyecto.
- **Revisión manual:** recorrido de interfaz, lectura de documentos y comprobación de capturas.

## Evidencia disponible para esta entrega

La validación interna documentada registra 28 pruebas backend aprobadas, compilación Python aprobada, build Vite aprobado, smoke E2E HTTP aprobado y recorrido funcional de navegador aprobado con Usuario y Administrador. El paquete incorpora ahora manuales versionados con capturas del Centro de gestión, este plan y el reporte de defectos.

## Límites

La ejecución de Docker/MySQL y el despliegue externo dependen del equipo de entrega. Las categorías y usuarios marcados como demostración son ficticios. Las vulnerabilidades reportadas por `npm audit` deben gestionarse mediante una decisión separada si se requiere actualizar dependencias.
