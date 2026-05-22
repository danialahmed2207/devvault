import { useState, useEffect } from 'react'
import { useParams, useNavigate, Link } from 'react-router-dom'
import { Prism as SyntaxHighlighter } from 'react-syntax-highlighter'
import { vscDarkPlus } from 'react-syntax-highlighter/dist/esm/styles/prism'
import ReactMarkdown from 'react-markdown'
import { api } from '../utils/api'

export default function ViewSnippet() {
  const { id } = useParams()
  const navigate = useNavigate()
  const [snippet, setSnippet] = useState(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  useEffect(() => {
    api.getSnippet(id)
      .then(setSnippet)
      .catch((err) => setError(err.message))
      .finally(() => setLoading(false))
  }, [id])

  const handleDelete = async () => {
    if (!confirm('Snippet wirklich löschen?')) return
    try {
      await api.deleteSnippet(id)
      navigate('/')
    } catch (err) {
      setError(err.message)
    }
  }

  if (loading) return <p style={{ color: 'var(--text-muted)' }}>Lade...</p>
  if (error) return <div className="error">{error}</div>
  if (!snippet) return <div className="error">Snippet nicht gefunden</div>

  return (
    <div className="snippet-detail">
      <h1>{snippet.title}</h1>
      <div className="meta">
        Sprache: <strong>{snippet.language}</strong>
        {snippet.is_public && <span> · 🌐 Öffentlich</span>}
      </div>

      {snippet.description && (
        <div className="markdown-body">
          <ReactMarkdown>{snippet.description}</ReactMarkdown>
        </div>
      )}

      <h3 style={{ marginTop: '1.5rem' }}>Code</h3>
      <SyntaxHighlighter
        language={snippet.language}
        style={vscDarkPlus}
        customStyle={{ borderRadius: 'var(--radius)', margin: '1rem 0' }}
      >
        {snippet.code}
      </SyntaxHighlighter>

      {snippet.tags && (
        <div className="snippet-meta">
          {snippet.tags.split(',').map((tag) => (
            <span key={tag} className="tag">{tag.trim()}</span>
          ))}
        </div>
      )}

      <div className="actions">
        <Link to={`/snippet/${id}/edit`} className="btn btn-secondary">✏️ Bearbeiten</Link>
        <button onClick={handleDelete} className="btn btn-danger">🗑️ Löschen</button>
        <Link to="/" className="btn btn-secondary">← Zurück</Link>
      </div>
    </div>
  )
}
