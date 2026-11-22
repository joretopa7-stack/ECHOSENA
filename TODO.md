# TODO — carga multimedia y vistas por rol (v5)

Estados: **Implementado en código** significa que el flujo aparece en el código y tiene verificación indicada; no equivale a integración E2E, MySQL real, despliegue o aprobación del checklist.

## Subida real de imágenes y video — Implementado en código; E2E pendiente

El Usuario autenticado puede adjuntar a una noticia propia en estado `PENDIENTE` hasta cinco imágenes JPEG/JPG, PNG o WebP de máximo 5 MiB cada una y hasta un video MP4 o WebM de máximo 50 MiB. Puede elegir una imagen de portada; una noticia tiene como máximo una portada y un video nunca puede serlo. Si adjunta imágenes, la primera queda como portada por defecto; el usuario puede elegir otra. Si no adjunta imágenes, la tarjeta no muestra una imagen inventada. El formulario exige seleccionar una categoría existente y el backend comprueba que exista. El backend valida extensión, MIME declarado contra lista permitida, firma binaria inicial, tamaño, cantidad, unicidad de portada, propiedad y estado; genera un nombre seguro, guarda bytes en filesystem privado configurable y metadata, y devuelve errores ante archivo inválido, excedente o fallo. Verificado con pruebas API/SQLite de archivos de prueba; no se decodificaron muestras reales de JPEG/PNG/WebP/MP4/WebM ni se ejecutó la migración en MySQL. La subida de multipart no tiene prueba E2E de navegador.

## Privacidad y moderación de medios — Implementado en código; E2E/MySQL pendiente

Los adjuntos de noticias no publicadas solo pueden consultarse por su autor y por Administrador; el autor puede consultar sus propias noticias, incluida una rechazada, pero solo puede gestionar medios de su propia noticia `PENDIENTE`. El público solo puede listar, ver y reproducir medios asociados a noticias `PUBLICADO`. Un Usuario no puede subir, ver ni borrar medios de noticias ajenas. El Administrador puede revisar medios y publicar/rechazar; el rechazo requiere motivo. Las reglas se aplican también en endpoints, no solo en la interfaz. Pruebas automatizadas con SQLite cubren permisos principales; faltan verificación MySQL y E2E.

## Interfaz Usuario — Implementada en código; prueba manual de navegador pendiente

El sitio ofrece registro de Usuario (sin opción pública para asignar Administrador), inicio/cierre de sesión, consulta/búsqueda/filtro de noticias públicas, formulario de nueva noticia con título, categoría obligatoria elegida del catálogo, contenido, selección/previsualización/quitar archivos antes de enviar y elección de portada entre las imágenes. Sin categorías cargadas, el formulario queda deshabilitado; `database/seed.sql` está vacío y las categorías deben aprobarse/cargarse por el equipo antes de probar una base nueva. La portada aparece en tarjetas públicas cuando existe. La UI informa resultado de cada archivo, lista “Mis aportes” y permite consultar estados/medios propios; un adjunto fallido se puede reintentar sin volver a crear la noticia. Vite build aprobado; no se hizo una prueba E2E interactiva contra API.

## Interfaz Administrador — Implementada en código; prueba manual/provisión pendiente

Una cuenta Administrador previamente aprovisionada puede iniciar sesión, ver cola de noticias pendientes, consultar texto y previsualizar/reproducir adjuntos privados, seleccionar otra portada y publicar o rechazar con motivo obligatorio. El registro público no puede crear ni escalar privilegios a Administrador. Build aprobado y reglas backend probadas parcialmente; no se ejecutó un flujo completo en navegador, no se aprovisionó una cuenta Admin real y la UI no ofrece CRUD de medios/categorías.

## Esquema, migración y almacenamiento — Implementado en código; MySQL/operación pendiente

El paquete incluye tabla `medios_noticia` en `database/schema.sql`, migración aditiva `database/migrations/20261122_02_medios_noticia.sql` para bases existentes, almacenamiento local configurable con `ECHOSENA_MEDIA_DIR` (por defecto `backend/media/noticias`), nombres aleatorios seguros y exclusión de `backend/media/` del repositorio/ZIP. La migración se inspeccionó como aditiva, pero no se ejecutó en MySQL. La persistencia de producción depende de un volumen/proveedor duradero y cotizado; no se supone que el filesystem de un hosting gratuito sea permanente.

## Documentación de interfaz y costo — Actualizada; revisión final de paquete pendiente

La documentación explica en español lo que puede hacer cada rol, el flujo de aprobación, formatos/tamaños/cantidades, seguridad, instalación/migración, límites de producción y costo de caja incremental. Deja explícito que el costo incremental de código/demo local es COP 0, que el presupuesto total propuesto permanece en COP 100.000 y que el hosting/almacenamiento duradero no está cotizado. Debe acompañarse con las salidas de pruebas y checksum del ZIP final.

## Evidencia ejecutada en v5

- Backend: **17 pruebas aprobadas**, SQLite y archivos de prueba; incluye comprobación de categoría existente; una advertencia deprecada `Starlette/httpx`.
- `python -m compileall -q app tests`: aprobado.
- `npm run build`: aprobado con Vite 7.3.6.
- Migración v5: revisión estática confirmó creación aditiva; sin `DROP`, `TRUNCATE` ni `DELETE`; no aplicada a una instancia MySQL.
- Pendiente: smoke/E2E de navegador, prueba de migración y persistencia en MySQL, despliegue y almacenamiento persistente de producción.
