const API_URL = import.meta.env.VITE_API_URL || '/api'
const SESSION_KEY = 'echosena.session'

export function leerSesion() {
  try {
    return JSON.parse(window.sessionStorage.getItem(SESSION_KEY) || 'null')
  } catch {
    return null
  }
}

export function guardarSesion(session) {
  window.sessionStorage.setItem(SESSION_KEY, JSON.stringify(session))
}

export function borrarSesion() {
  window.sessionStorage.removeItem(SESSION_KEY)
}

function tokenActual() {
  return leerSesion()?.access_token || ''
}

async function request(path, options = {}) {
  const { headers: customHeaders, responseType, ...requestOptions } = options
  const headers = new Headers(customHeaders || {})
  const token = tokenActual()
  if (token) headers.set('Authorization', `Bearer ${token}`)
  if (requestOptions.body && !(requestOptions.body instanceof FormData) && !headers.has('Content-Type')) {
    headers.set('Content-Type', 'application/json')
  }

  const response = await fetch(`${API_URL}${path}`, {
    ...requestOptions,
    headers,
  })

  if (responseType === 'blob') {
    if (!response.ok) throw await crearError(response)
    return response.blob()
  }

  const text = await response.text()
  let data = null
  try {
    data = text ? JSON.parse(text) : null
  } catch {
    data = text
  }

  if (!response.ok) {
    const detail = data?.detail || data?.message
    const message = typeof detail === 'string' ? detail : detail ? JSON.stringify(detail) : `Error HTTP ${response.status}`
    throw new Error(message)
  }
  return data
}

async function crearError(response) {
  let message = `Error HTTP ${response.status}`
  try {
    const data = await response.clone().json()
    const detail = data?.detail || data?.message
    if (detail) message = typeof detail === 'string' ? detail : JSON.stringify(detail)
  } catch {
    // La API puede responder texto o un cuerpo vacío.
  }
  return new Error(message)
}

export function iniciarSesion(correo, password) {
  return request('/auth/login', {
    method: 'POST',
    body: JSON.stringify({ correo, password }),
  })
}

export function registrarUsuario(nombre, correo, password) {
  return request('/usuarios/', {
    method: 'POST',
    body: JSON.stringify({ nombre, correo, password }),
  })
}

export function obtenerNoticias() {
  return request('/noticias/')
}

export function obtenerCategorias() {
  return request('/categorias/')
}

export function obtenerNoticia(id) {
  return request(`/noticias/${encodeURIComponent(id)}`)
}

export function crearNoticia({ categoria_id, titulo, contenido }) {
  return request('/noticias/', {
    method: 'POST',
    body: JSON.stringify({ categoria_id, titulo, contenido }),
  })
}

export function cambiarEstadoNoticia(id, estado, motivo_rechazo) {
  const body = { estado }
  if (motivo_rechazo !== undefined) body.motivo_rechazo = motivo_rechazo
  return request(`/noticias/${encodeURIComponent(id)}/estado`, {
    method: 'PATCH',
    body: JSON.stringify(body),
  })
}

export function obtenerMediosPorNoticia(noticiaId) {
  return request(`/medios-noticia/noticia/${encodeURIComponent(noticiaId)}`)
}

export function obtenerArchivoMedio(medioId) {
  return request(`/medios-noticia/${encodeURIComponent(medioId)}/archivo`, {
    responseType: 'blob',
  })
}

export function subirMedio(noticiaId, archivo, esPortada = false) {
  const form = new FormData()
  form.append('noticia_id', String(noticiaId))
  form.append('archivo', archivo)
  form.append('es_portada', String(esPortada))
  return request('/medios-noticia', { method: 'POST', body: form })
}

export function cambiarPortada(medioId) {
  return request(`/medios-noticia/${encodeURIComponent(medioId)}/portada`, {
    method: 'PATCH',
    body: JSON.stringify({}),
  })
}

export function obtenerComentariosPorNoticia(noticiaId) {
  return request(`/comentarios/noticia/${encodeURIComponent(noticiaId)}`)
}

export function crearComentario(noticiaId, contenido) {
  return request('/comentarios/', {
    method: 'POST',
    body: JSON.stringify({ noticia_id: noticiaId, contenido }),
  })
}

export function crearReporte(noticiaId, motivo) {
  return request('/reportes/', {
    method: 'POST',
    body: JSON.stringify({ noticia_id: noticiaId, motivo }),
  })
}

export function obtenerVerificaciones() {
  return request('/verificaciones/')
}

export function obtenerEvidencias() {
  return request('/evidencias/')
}
