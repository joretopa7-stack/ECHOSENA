const API_URL = import.meta.env.VITE_API_URL || '/api'

async function request(path, options = {}) {
  const response = await fetch(`${API_URL}${path}`, {
    headers: {
      'Content-Type': 'application/json',
      ...(options.headers || {}),
    },
    ...options,
  })

  const text = await response.text()
  let data = null
  try {
    data = text ? JSON.parse(text) : null
  } catch {
    data = text
  }

  if (!response.ok) {
    const message = data?.detail || data?.message || `Error HTTP ${response.status}`
    throw new Error(message)
  }

  return data
}

export function obtenerNoticias() {
  return request('/noticias/')
}

export function obtenerCategorias() {
  return request('/categorias/')
}

export function obtenerNoticia(id) {
  return request(`/noticias/${id}`)
}

export function obtenerImagenesPorNoticia(id) {
  return request(`/imagenes-noticia/noticia/${id}`)
}
