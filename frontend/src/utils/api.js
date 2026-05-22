const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8001'

function getToken() {
  return localStorage.getItem('token')
}

async function fetchJson(url, options = {}) {
  const token = getToken()
  const res = await fetch(`${API_URL}${url}`, {
    headers: {
      'Content-Type': 'application/json',
      ...(token ? { Authorization: `Bearer ${token}` } : {}),
      ...options.headers,
    },
    ...options,
  })
  if (!res.ok) {
    const err = await res.json().catch(() => ({ detail: 'Fehler' }))
    throw new Error(err.detail || `HTTP ${res.status}`)
  }
  return res.json()
}

export const api = {
  login: (username, password) =>
    fetchJson('/auth/login', { method: 'POST', body: JSON.stringify({ username, email: `${username}@dev.local`, password }) }),
  register: (username, email, password) =>
    fetchJson('/auth/register', { method: 'POST', body: JSON.stringify({ username, email, password }) }),
  getSnippets: (search = '') =>
    fetchJson(`/snippets/?${search ? `search=${encodeURIComponent(search)}&` : ''}limit=100`),
  getSnippet: (id) => fetchJson(`/snippets/${id}`),
  createSnippet: (data) => fetchJson('/snippets/', { method: 'POST', body: JSON.stringify(data) }),
  updateSnippet: (id, data) => fetchJson(`/snippets/${id}`, { method: 'PUT', body: JSON.stringify(data) }),
  deleteSnippet: (id) => fetchJson(`/snippets/${id}`, { method: 'DELETE' }),
}
