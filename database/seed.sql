-- DATOS DE DEMOSTRACION: completamente ficticios y solo para desarrollo/pruebas.
-- Las categorias marcadas [DEMO] no son un catalogo aprobado para produccion.
-- Los correos usan el dominio reservado .invalid.
-- Las contrasenas almacenadas son hashes bcrypt de secretos aleatorios descartados;
-- no existe una clave de inicio de sesion asociada ni se crea un Administrador.
-- No se insertan medios porque este seed no crea archivos binarios en disco.

START TRANSACTION;

INSERT INTO usuarios (nombre, correo, password, rol)
VALUES
    (
        'Autora ficticia de demostracion',
        'autora.demo@echosena.invalid',
        '$2b$12$PSoKbZ.4I8knZxsC69ubuuYvpS05CMxYCW2m3EE8p1Df./CKx9Lr2',
        'Usuario'
    ),
    (
        'Reportante ficticio de demostracion',
        'reportante.demo@echosena.invalid',
        '$2b$12$zZ7dTe4da4nV5khz9/5urOdKpNHvKXK29oOP3k2yXsHd3/bknIrQO',
        'Usuario'
    )
ON DUPLICATE KEY UPDATE id = LAST_INSERT_ID(id);

INSERT INTO categorias (nombre, descripcion)
VALUES
    (
        '[DEMO] Ciencia y tecnologia',
        'Categoria sintetica ficticia; requiere aprobacion del equipo antes de uso real.'
    ),
    (
        '[DEMO] Alfabetizacion digital',
        'Categoria sintetica ficticia; requiere aprobacion del equipo antes de uso real.'
    )
ON DUPLICATE KEY UPDATE id = LAST_INSERT_ID(id);

SET @demo_autora_id = (
    SELECT id FROM usuarios
    WHERE correo = 'autora.demo@echosena.invalid'
    LIMIT 1
);
SET @demo_reportante_id = (
    SELECT id FROM usuarios
    WHERE correo = 'reportante.demo@echosena.invalid'
    LIMIT 1
);
SET @demo_ciencia_id = (
    SELECT id FROM categorias
    WHERE nombre = '[DEMO] Ciencia y tecnologia'
    LIMIT 1
);
SET @demo_alfabetizacion_id = (
    SELECT id FROM categorias
    WHERE nombre = '[DEMO] Alfabetizacion digital'
    LIMIT 1
);

INSERT INTO noticias (
    usuario_id, categoria_id, titulo, contenido, estado, motivo_rechazo, fecha_publicacion
)
SELECT
    @demo_autora_id,
    @demo_ciencia_id,
    '[FICTICIA] Registro de datos simulados en laboratorio escolar',
    'Contenido enteramente ficticio para pruebas de EchoSena. No describe hechos, personas, instituciones ni mediciones reales.',
    'PUBLICADO',
    NULL,
    CURRENT_TIMESTAMP
WHERE @demo_autora_id IS NOT NULL
  AND @demo_ciencia_id IS NOT NULL
  AND NOT EXISTS (
      SELECT 1 FROM noticias
      WHERE usuario_id = @demo_autora_id
        AND titulo = '[FICTICIA] Registro de datos simulados en laboratorio escolar'
  );

INSERT INTO noticias (
    usuario_id, categoria_id, titulo, contenido, estado, motivo_rechazo, fecha_publicacion
)
SELECT
    @demo_autora_id,
    @demo_alfabetizacion_id,
    '[FICTICIA] Actividad de alfabetizacion digital de ejemplo',
    'Registro sintetico en estado PENDIENTE para verificar el flujo editorial; no corresponde a una convocatoria real.',
    'PENDIENTE',
    NULL,
    NULL
WHERE @demo_autora_id IS NOT NULL
  AND @demo_alfabetizacion_id IS NOT NULL
  AND NOT EXISTS (
      SELECT 1 FROM noticias
      WHERE usuario_id = @demo_autora_id
        AND titulo = '[FICTICIA] Actividad de alfabetizacion digital de ejemplo'
  );

INSERT INTO noticias (
    usuario_id, categoria_id, titulo, contenido, estado, motivo_rechazo, fecha_publicacion
)
SELECT
    @demo_autora_id,
    @demo_ciencia_id,
    '[FICTICIA] Caso de rechazo para probar el motivo editorial',
    'Contenido ficticio de laboratorio para comprobar el estado RECHAZADO y su motivo asociado.',
    'RECHAZADO',
    'Motivo ficticio de prueba; no representa una decision editorial real.',
    NULL
WHERE @demo_autora_id IS NOT NULL
  AND @demo_ciencia_id IS NOT NULL
  AND NOT EXISTS (
      SELECT 1 FROM noticias
      WHERE usuario_id = @demo_autora_id
        AND titulo = '[FICTICIA] Caso de rechazo para probar el motivo editorial'
  );

SET @demo_noticia_publicada_id = (
    SELECT id FROM noticias
    WHERE usuario_id = @demo_autora_id
      AND titulo = '[FICTICIA] Registro de datos simulados en laboratorio escolar'
    LIMIT 1
);

INSERT INTO comentarios (noticia_id, usuario_id, contenido)
SELECT
    @demo_noticia_publicada_id,
    @demo_reportante_id,
    'Comentario ficticio de demostracion; no corresponde a una persona real.'
WHERE @demo_noticia_publicada_id IS NOT NULL
  AND @demo_reportante_id IS NOT NULL
  AND NOT EXISTS (
      SELECT 1 FROM comentarios
      WHERE noticia_id = @demo_noticia_publicada_id
        AND usuario_id = @demo_reportante_id
        AND contenido = 'Comentario ficticio de demostracion; no corresponde a una persona real.'
  );

INSERT INTO reportes (noticia_id, usuario_id, motivo, estado)
SELECT
    @demo_noticia_publicada_id,
    @demo_reportante_id,
    'Reporte ficticio de demostracion para probar el registro y seguimiento.',
    'Pendiente'
WHERE @demo_noticia_publicada_id IS NOT NULL
  AND @demo_reportante_id IS NOT NULL
  AND NOT EXISTS (
      SELECT 1 FROM reportes
      WHERE noticia_id = @demo_noticia_publicada_id
        AND usuario_id = @demo_reportante_id
        AND motivo = 'Reporte ficticio de demostracion para probar el registro y seguimiento.'
  );

COMMIT;
