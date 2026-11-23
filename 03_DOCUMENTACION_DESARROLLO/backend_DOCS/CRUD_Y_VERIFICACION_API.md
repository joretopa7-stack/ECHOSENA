# CRUD y verificación de la API backend

**Fecha:** 22 de noviembre de 2026, UTC−05:00  
**Versión de referencia:** copia aislada derivada del ZIP vigente; sin commit Git confirmado.  
**Registro cronológico:** [bitácora de la corrección](../../06_DOCUMENTACION_DESPLIEGUE_FUNCIONAMIENTO/2026-11-22_21-16_correccion-delete-noticias.md).  
**Cobertura de pruebas:** [pruebas CRUD backend](../test_DOCS/PRUEBAS_CRUD_BACKEND.md).

## Alcance

En esta actualización se amplió la cobertura API/CRUD de usuarios, noticias, comentarios, categorías, reportes, verificaciones y evidencias. La única modificación a la lógica de producto fue corregir la serialización de la respuesta al eliminar noticias. Los demás controladores, rutas, esquemas, modelos y configuración se conservaron sin cambios.

## Corrección de `DELETE /api/noticias/{id}`

La ruta declara `NoticiaResponse` como formato de respuesta. Antes de la corrección, llamaba al controlador de eliminación, que borraba el registro y confirmaba la transacción antes de devolver la instancia SQLAlchemy. Al serializarla, FastAPI intentaba acceder a las relaciones `categoria` y `usuario`; como el objeto ya no estaba ligado a una sesión, se producía `DetachedInstanceError` dentro de un `ResponseValidationError`.

La ruta ahora obtiene la noticia usando la identidad del administrador autenticado, valida/materializa `NoticiaResponse` mientras la sesión y las relaciones están disponibles y, después, ejecuta el borrado mediante el controlador. Si el identificador no existe, conserva el 404. Se mantienen la misma ruta, método, código de éxito y forma de respuesta establecidos por la API.

## Efectos y límites

La corrección se limita a `backend/app/routes/noticias.py`. No cambia el esquema de datos, los modelos SQLAlchemy, las migraciones, el estado de la noticia, los permisos del endpoint ni el contrato de respuesta. La prueba de integración usa SQLite en memoria y datos ficticios; no demuestra compatibilidad con MySQL, persistencia real, interacción E2E ni despliegue.

No se alteraron las decisiones de dominio aún pendientes enumeradas en `DOCUMENTOS_Y_VIGENCIA.md`.
