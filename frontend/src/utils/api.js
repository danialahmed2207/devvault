const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8001'

async function fetchJson(url, options = {}) {
  const res = await fetch(`${API_URL}${url}`, {
    headers: { 'Content-Type': 'application/json', ...options.headers },
    ...options,
  })
  if (!res.ok) {
    const err = await res.json().catch(() => ({ detail: 'Fehler' }))
    throw new Error(err.detail || `HTTP ${res.status}`)
  }
  return res.json()
}

export const api = {
  getSnippets: (search = '') =>
    fetchJson(`/snippets/?${search ? `search=${encodeURIComponent(search)}&` : ''}limit=100`),
  getSnippet: (id) => fetchJson(`/snippets/${id}`),
  createSnippet: (data) =>
    fetchJson('/snippets/', { method: 'POST', body: JSON.stringify(data) }),
  updateSnippet: (id, data) =>
    fetchJson(`/snippets/${id}`, { method: 'PUT', body: JSON.stringify(data) }),
  deleteSnippet: (id) =>
    fetchJson(`/snippets/${id}`, { method: 'DELETE' }),
}
