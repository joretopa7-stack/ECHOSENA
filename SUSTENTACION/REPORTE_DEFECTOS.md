# Reporte de defectos — EchoSena

**Versión:** 1.1  
**Fecha:** 9 de diciembre de 2026  
**Estado:** revisión de entrega

## Resumen

La instructora indicó que los criterios principales de la entrega estaban correctos. Este documento registra los defectos o riesgos técnicos observados durante la revisión para darles seguimiento sin presentarlos como fallos funcionales confirmados.

## Registro

| ID | Hallazgo | Severidad | Estado | Evidencia / acción |
|---|---|---:|---|---|
| DEF-001 | El tablero Kanban del GitHub Project 5 aún debe quedar actualizado con las tareas y descripciones de cierre. | Alta para la entrega | Pendiente externo | Actualizar `users/joretopa7-stack/projects/5` con las tarjetas y descripciones indicadas en `GITHUB_PROJECT_5_TABLERO.md`. |
| DEF-002 | Los manuales no tenían una versión consolidada con capturas visuales del proyecto en el paquete adjunto. | Media | Corregido | Se agregaron `Manual_de_usuario_ECHOSENA_con_capturas_v1.1.docx` y `Manual_tecnico_ECHOSENA_con_capturas_v1.1.docx`. |
| DEF-003 | Faltaba un plan único que reuniera estándares, métricas y herramientas de calidad. | Media | Corregido | Se agregó `PLAN_ASEGURAMIENTO_CALIDAD.md`. |
| DEF-004 | Faltaba un reporte formal de defectos y su estado. | Media | Corregido | Se agregó este documento. |
| DEF-005 | `npm audit` reportó vulnerabilidades altas en dependencias frontend durante una revisión previa. | Media | Registrado | No se ejecuta `npm audit fix` porque cambiar dependencias requiere alcance y verificación independiente. |
| DEF-006 | La validación de Docker/MySQL del equipo de entrega y el despliegue externo no se puede demostrar desde el paquete. | Baja | Limitación documentada | Mantener como validación del entorno de entrega, no como defecto del código. |

## Criterio de cierre

Un defecto se marca como corregido cuando el archivo o configuración correspondiente existe, se revisa y la evidencia se enlaza desde la matriz de entrega. El DEF-001 requiere acceso al GitHub Project y permanece pendiente hasta confirmar que las tarjetas y sus descripciones son visibles allí.
