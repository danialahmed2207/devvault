import { useState, useEffect } from 'react'
import { useParams, useNavigate } from 'react-router-dom'
import { api } from '../utils/api'
import SnippetForm from '../components/SnippetForm'

export default function EditSnippet() {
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

  const handleUpdate = async (data) => {
    await api.updateSnippet(id, data)
    navigate(`/snippet/${id}`)
  }

  if (loading) return <p style={{ color: 'var(--text-muted)' }}>Lade...</p>
  if (error) return <div className="error">{error}</div>

  return (
    <div>
      <h2>Snippet bearbeiten</h2>
      <SnippetForm initial={snippet} onSubmit={handleUpdate} submitLabel="Speichern" />
    </div>
  )
}
