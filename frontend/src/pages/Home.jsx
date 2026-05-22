import { useState, useEffect } from 'react'
import { Link } from 'react-router-dom'
import { api } from '../utils/api'

export default function Home() {
  const [snippets, setSnippets] = useState([])
  const [search, setSearch] = useState('')
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  const fetchSnippets = async (q = '') => {
    setLoading(true)
    try {
      const data = await api.getSnippets(q)
      setSnippets(data)
      setError(null)
    } catch (err) {
      setError(err.message)
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    fetchSnippets()
  }, [])

  useEffect(() => {
    const timer = setTimeout(() => fetchSnippets(search), 300)
    return () => clearTimeout(timer)
  }, [search])

  return (
    <div>
      <input
        className="search-bar"
        type="text"
        placeholder="🔍 Snippets durchsuchen..."
        value={search}
        onChange={(e) => setSearch(e.target.value)}
      />

      {error && <div className="error">{error}</div>}

      {loading ? (
        <p style={{ color: 'var(--text-muted)' }}>Lade Snippets...</p>
      ) : snippets.length === 0 ? (
        <div className="empty-state">
          <p>Keine Snippets gefunden.</p>
          <Link to="/new" className="btn-primary">Erstelle dein erstes Snippet</Link>
        </div>
      ) : (
        <div className="snippet-grid">
          {snippets.map((s) => (
            <Link to={`/snippet/${s.id}`} key={s.id} className="snippet-card">
              <h3>{s.title}</h3>
              {s.description && <p>{s.description}</p>}
              <div className="snippet-meta">
                <span className="language-badge">{s.language}</span>
                {s.tags && s.tags.split(',').map((tag) => (
                  <span key={tag} className="tag">{tag.trim()}</span>
                ))}
              </div>
            </Link>
          ))}
        </div>
      )}
    </div>
  )
}
