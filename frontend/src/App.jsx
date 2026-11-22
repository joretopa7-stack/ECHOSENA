import { useEffect, useMemo, useState } from 'react'
import {
  obtenerCategorias,
  obtenerImagenesPorNoticia,
  obtenerNoticia,
  obtenerNoticias,
} from './services/api'

const coloresEstado = {
  Pendiente: 'status--pending',
  Aceptado: 'status--accepted',
  Rechazado: 'status--rejected',
  Falsa: 'status--false',
  Corregida: 'status--corrected',
}

const estados = ['Pendiente', 'Aceptado', 'Rechazado', 'Falsa', 'Corregida']

function Estado({ children }) {
  const estado = children || 'Pendiente'
  return (
    <span className={`status ${coloresEstado[estado] ?? ''}`}>
      <span className="status__dot" />
      {estado}
    </span>
  )
}

function normalizarNoticia(noticia) {
  return {
    id: noticia.id_noticia ?? noticia.id ?? noticia.noticia_id,
    titulo: noticia.titulo ?? 'Sin título',
    categoria:
      noticia.categoria?.nombre ?? noticia.nombre_categoria ?? noticia.categoria ?? 'Sin categoría',
    idCategoria: noticia.id_categoria ?? noticia.categoria_id,
    estado: noticia.estado ?? 'Pendiente',
    fecha: noticia.fecha_publicacion ?? noticia.fecha_creacion ?? noticia.fecha_actualizacion ?? null,
    descripcion: noticia.resumen ?? noticia.contenido ?? 'Sin descripción disponible.',
    contenido: noticia.contenido ?? '',
    autor: noticia.usuario?.nombre ?? noticia.nombre_usuario ?? noticia.autor ?? 'Usuario',
    visitas: noticia.visitas ?? 0,
  }
}

function formatearFecha(fecha) {
  if (!fecha) return 'Fecha no disponible'
  const value = new Date(fecha)
  if (Number.isNaN(value.getTime())) return String(fecha)
  return value.toLocaleDateString('es-CO', {
    day: '2-digit',
    month: 'short',
    year: 'numeric',
  })
}

export default function App() {
  const [noticias, setNoticias] = useState([])
  const [categorias, setCategorias] = useState([])
  const [busqueda, setBusqueda] = useState('')
  const [categoriaSeleccionada, setCategoriaSeleccionada] = useState('')
  const [cargando, setCargando] = useState(true)
  const [error, setError] = useState('')
  const [seleccionada, setSeleccionada] = useState(null)
  const [imagenes, setImagenes] = useState([])

  useEffect(() => {
    async function cargar() {
      try {
        setCargando(true)
        setError('')
        const [noticiasData, categoriasData] = await Promise.all([
          obtenerNoticias(),
          obtenerCategorias(),
        ])

        setNoticias(Array.isArray(noticiasData) ? noticiasData.map(normalizarNoticia) : [])
        setCategorias(Array.isArray(categoriasData) ? categoriasData : [])
      } catch (err) {
        setError(`No se pudo conectar con la API: ${err.message}`)
      } finally {
        setCargando(false)
      }
    }

    cargar()
  }, [])

  const filtradas = useMemo(() => {
    const termino = busqueda.toLowerCase().trim()
    return noticias.filter((n) => {
      const coincideTexto = `${n.titulo} ${n.categoria} ${n.descripcion}`
        .toLowerCase()
        .includes(termino)
      const coincideCategoria = !categoriaSeleccionada || String(n.idCategoria) === String(categoriaSeleccionada)
      return coincideTexto && coincideCategoria
    })
  }, [noticias, busqueda, categoriaSeleccionada])

  async function abrirNoticia(noticia) {
    setSeleccionada(noticia)
    try {
      const [detalle, imgs] = await Promise.all([
        obtenerNoticia(noticia.id),
        obtenerImagenesPorNoticia(noticia.id),
      ])
      setSeleccionada(normalizarNoticia(detalle))
      setImagenes(Array.isArray(imgs) ? imgs : [])
    } catch {
      setImagenes([])
    }
  }

  return (
    <div className="app-shell">
      <header className="topbar">
        <a className="brand" href="#inicio" aria-label="EchoSena inicio">
          <span className="brand__mark">E</span>
          <span>
            <strong>EchoSena</strong>
            <small>Información con contexto</small>
          </span>
        </a>

        <nav className="nav" aria-label="Navegación principal">
          <a className="nav__link nav__link--active" href="#noticias">Noticias</a>
          <a className="nav__link" href="#verificacion">Verificación</a>
          <a className="nav__link" href="#reportes">Reportes</a>
        </nav>

        <a className="button button--outline" href="http://127.0.0.1:8000/docs" target="_blank" rel="noreferrer">
          Swagger API
        </a>
      </header>

      <main id="inicio">
        <section className="hero">
          <div className="hero__content">
            <span className="eyebrow">Antes de compartir, verifica.</span>
            <h1>La información también <span>se contrasta.</span></h1>
            <p>
              EchoSena organiza noticias, reportes y verificaciones para ayudar
              a distinguir información confiable de contenido que necesita revisión.
            </p>
            <div className="hero__actions">
              <a className="button button--primary" href="#noticias">Explorar noticias</a>
              <a className="button button--ghost" href="#verificacion">Ver cómo funciona</a>
            </div>
          </div>

          <div className="verification-card" id="verificacion">
            <div className="verification-card__header">
              <span className="icon-box">✓</span>
              <div>
                <strong>Estado de verificación</strong>
                <small>{seleccionada ? `Noticia #${seleccionada.id}` : 'Noticias de la API'}</small>
              </div>
            </div>
            <div className="verification-card__body">
              <Estado>{seleccionada?.estado || filtradas[0]?.estado || 'Pendiente'}</Estado>
              <p>
                {seleccionada?.titulo || ' El estado mostrado proviene de los datos registrados en la API. '}
              </p>
            </div>
            <div className=" verification-card__footer ">
              <span>Última publicación</span>
              <strong>{formatearFecha(seleccionada?.fecha || filtradas[0]?.fecha)}</strong>
            </div>
          </div>
        </section>

        <section className="section" id="noticias">
          <div className="section-heading">
            <div>
              <span className="eyebrow">Actualidad</span>
              <h2>Noticias recientes</h2>
            </div>
            <div className="filters">
              <label className="search">
                <span>⌕</span>
                <input
                  value={busqueda}
                  onChange={(e) => setBusqueda(e.target.value)}
                  placeholder="Buscar noticia..."
                  aria-label="Buscar noticia"
                />
              </label>
              <select
                className=" category-select "
                value={categoriaSeleccionada}
                onChange={(e) => setCategoriaSeleccionada(e.target.value)}
                aria-label="Filtrar por categoría"
              >
                <option value="">Todas las categorías</option>
                {categorias.map((cat) => (
                  <option key={cat.id_categoria ?? cat.id} value={cat.id_categoria ?? cat.id}>
                    {cat.nombre}
                  </option>
                ))}
              </select>
            </div>
          </div>

          {cargando && <div className="notice-box">Cargando noticias desde FastAPI…</div>}
          {error && <div className="notice-box notice-box--error">{error}</div>}

          {!cargando && !error && (
            <div className="news-grid">
              {filtradas.map((noticia) => (
                <article className="news-card" key={noticia.id ?? noticia.titulo}>
                  <div className="news-card__meta">
                    <span className="category">{noticia.categoria}</span>
                    <Estado>{noticia.estado}</Estado>
                  </div>
                  <h3>{noticia.titulo}</h3>
                  <p>{noticia.descripcion}</p>
                  <div className="news-card__bottom">
                    <span>{formatearFecha(noticia.fecha)}</span>
                    <button className="text-button" onClick={() => abrirNoticia(noticia)}>
                      Leer más
                    </button>
                  </div>
                </article>
              ))}
            </div>
          )}

          {!cargando && !error && filtradas.length === 0 && (
            <div className="notice-box">No hay noticias que coincidan con la búsqueda.</div>
          )}
        </section>

        <section className="section section--soft" id="reportes">
          <div className="section-heading">
            <div>
              <span className="eyebrow">Transparencia</span>
              <h2>Estados del sistema</h2>
            </div>
          </div>

          <div className="status-panel">
            {estados.map((estado) => (
              <div className="status-row" key={estado}>
                <Estado>{estado}</Estado>
                <span>
                  {estado === 'Pendiente' && 'La revisión todavía está en proceso.'}
                  {estado === 'Aceptado' && 'La información fue validada.'}
                  {estado === 'Rechazado' && 'El reporte no fue aprobado.'}
                  {estado === 'Falsa' && 'La información fue determinada como falsa.'}
                  {estado === 'Corregida' && 'La información fue modificada después de la revisión.'}
                </span>
              </div>
            ))}
          </div>
        </section>
      </main>

      {seleccionada && (
        <div className="modal-backdrop" onClick={() => setSeleccionada(null)}>
          <article className="modal" onClick={(e) => e.stopPropagation()}>
            <button className="modal__close" onClick={() => setSeleccionada(null)} aria-label="Cerrar">×</button>
            <span className="eyebrow">Detalle de noticia</span>
            <h2>{seleccionada.titulo}</h2>
            <div className="news-card__meta">
              <span className="category">{seleccionada.categoria}</span>
              <Estado>{seleccionada.estado}</Estado>
            </div>
            <p>{seleccionada.contenido || seleccionada.descripcion}</p>
            <small>Autor: {seleccionada.autor} · Visitas: {seleccionada.visitas}</small>
            {imagenes.length > 0 && (
              <div className="image-list">
                {imagenes.map((imagen) => (
                  <img
                    key={imagen.id_imagen ?? imagen.id ?? imagen.url ?? imagen.ruta_archivo}
                    src={imagen.url ?? imagen.ruta_archivo}
                    alt={imagen.descripcion || imagen.nombre_archivo || 'Imagen de la noticia'}
                  />
                ))}
              </div>
            )}
          </article>
        </div>
      )}

      <footer className="footer">
        <strong>EchoSena</strong>
        <span>Frontend React conectado a la API FastAPI del proyecto.</span>
      </footer>
    </div>
  )
}
