# EchoSena — informe de conversión PDF v3

**Fecha:** 22 de noviembre de 2026  
**Proyecto base:** `ECHOSENA-main-corregido-v2.zip`  
**SHA-256 de la base:** `4be961690d5ec4c634af5e58e64415cf45d4f4b04ae6dc2d16c2ddeb12dc70de`  
**Fuente documental recibida:** `ECHOSENA-PDF.zip`, SHA-256 `b48e57ba69982f111467a3b9cdd5578ce7bab7041ce1044985c7cfe4bfaa6bcc`

## Resultado de la actualización

Se generó una nueva versión del proyecto con las carpetas `01_ANÁLISIS_INICIAL/` y `02_MODELOS/` organizadas para contener solo archivos PDF. Se mantuvieron intactos los 11 PDFs recibidos y se añadieron 11 conversiones (7 de DOCX/XLSX y 4 de imágenes). Los 11 originales editables/imagen se preservaron byte por byte bajo `FUENTES_ORIGINALES/`, fuera de 01/02. Las conversiones derivadas se marcan en su nombre y se separan de los PDFs recibidos para no confundir una exportación con una especificación vigente.

## Método y calidad comprobada

- DOCX/XLSX: LibreOffice en modo headless a PDF. Los PDFs de Word conservan texto seleccionable. Los cuatro XLSX se procesaron en copias temporales con áreas de impresión reales; se usó orientación apaisada A3, escala a una página de ancho, paginación vertical natural y encabezado repetido. Los archivos editables originales no se alteraron.
- Imágenes: se incrustaron sin recorte, cambio de proporción ni ampliación artificial. `pdfimages -list` confirmó los píxeles originales: captura 785×452 a 120 ppi; casos de uso 2403×1368 a 200 ppi; MER 2433×1292 a 200 ppi; MR 1973×1165 a 200 ppi.
- Texto de las siete fuentes Office: la verificación automatizada encontró **100% de cobertura de tokens textuales relevantes** entre fuente y PDF convertido. Se inspeccionaron visualmente muestras del inventario, reglas, diccionario, requisito y taller, además de las cuatro imágenes convertidas.
- Las exportaciones tienen texto e imágenes legibles al ampliar; todos los PDFs son no vacíos y cuentan con páginas válidas. La captura de WhatsApp tiene resolución intrínseca de 785×452: el PDF mantiene esa calidad fuente, no inventa detalle adicional.

Las conversiones pueden paginar distinto de los PDFs recibidos (por ejemplo, requisito convertido del DOCX: 6 páginas frente a 4 del PDF recibido; taller convertido: 16 frente a 8). Por eso ambas versiones se conservaron: el PDF recibido se mantiene como referencia del paquete documental actual; el archivo con sufijo `_DESDE_..._ORIGINAL` es solo la conversión directa del editable/fuente.

## Estado del código y pruebas

No se modificaron código, esquema ni migración para esta entrega. Se compararon 84 archivos heredados ajenos a documentos y material fuente con v2: son idénticos byte por byte; además, los 11 PDFs recibidos y los 11 originales editables se contrastaron por bytes y permanecen idénticos.

| Verificación en staging v3 | Resultado | Alcance/límite |
|---|---|---|
| Pytest backend | **11 aprobadas** | SQLite y pruebas de API/configuración; una advertencia no bloqueante de deprecación Starlette/httpx. |
| `python -m compileall -q app tests` | Aprobado | Sintaxis/compilación Python. |
| `npm run build` | Aprobado | Vite 7.3.6; dependencias reutilizadas de la verificación anterior y artefactos temporales eliminados al terminar. |
| PDFs bajo `01/02` | **22/22 válidos**, cero archivos no PDF | `pdfinfo`/`pdftotext` exitosos y al menos una página por archivo. |

MySQL real, aplicación de migración, persistencia real, carga/servicio binario de imágenes y cobertura CRUD completa siguen sin verificarse.

La clasificación de documentos y las decisiones de dominio abiertas se mantienen en `DOCUMENTOS_Y_VIGENCIA.md`. Los asuntos pendientes no cambian por convertir archivos: rol Verificador, estado `REPORTADO`, cascadas, verificaciones múltiples, anonimato de reportes y normalización de estados siguen requiriendo decisión.

## Integridad del ZIP v3

El ZIP corregido v3 se generó con 120 archivos. `unzip -t` terminó sin errores; se extrajo en un directorio limpio y los SHA-256 de los **120/120** archivos coinciden con el staging. En la extracción, `01_ANÁLISIS_INICIAL/` y `02_MODELOS/` contienen en conjunto exactamente 22 PDFs y ningún archivo no PDF. El paquete no incluye `.env`, `.venv`, `node_modules`, `dist`, cachés ni bytecode. El ZIP fuente y las versiones corregidas anteriores v1/v2 no se sobrescribieron. El checksum definitivo del ZIP se entrega en su sidecar `.sha256`.
