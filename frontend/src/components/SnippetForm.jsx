import { useState } from 'react'
import { useNavigate } from 'react-router-dom'

const LANGUAGES = [
  'plaintext', 'javascript', 'typescript', 'python', 'html', 'css',
  'sql', 'bash', 'json', 'yaml', 'docker', 'go', 'rust', 'java'
]

export default function SnippetForm({ initial = {}, onSubmit, submitLabel }) {
  const navigate = useNavigate()
  const [form, setForm] = useState({
    title: initial.title || '',
    description: initial.description || '',
    code: initial.code || '',
    language: initial.language || 'plaintext',
    tags: initial.tags || '',
    is_public: initial.is_public || false,
  })
  const [error, setError] = useState(null)
  const [saving, setSaving] = useState(false)

  const handleChange = (e) => {
    const { name, value, type, checked } = e.target
    setForm((f) => ({ ...f, [name]: type === 'checkbox' ? checked : value }))
  }

  const handleSubmit = async (e) => {
    e.preventDefault()
    setSaving(true)
    try {
      await onSubmit(form)
    } catch (err) {
      setError(err.message)
    } finally {
      setSaving(false)
    }
  }

  return (
    <form onSubmit={handleSubmit}>
      {error && <div className="error">{error}</div>}

      <div className="form-group">
        <label>Titel</label>
        <input name="title" value={form.title} onChange={handleChange} required />
      </div>

      <div className="form-group">
        <label>Beschreibung (Markdown unterstützt)</label>
        <textarea name="description" value={form.description} onChange={handleChange} rows={4} />
      </div>

      <div className="form-group">
        <label>Sprache</label>
        <select name="language" value={form.language} onChange={handleChange}>
          {LANGUAGES.map((lang) => (
            <option key={lang} value={lang}>{lang}</option>
          ))}
        </select>
      </div>

      <div className="form-group">
        <label>Code</label>
        <textarea name="code" value={form.code} onChange={handleChange} rows={12} required />
      </div>

      <div className="form-group">
        <label>Tags (kommasepariert)</label>
        <input name="tags" value={form.tags} onChange={handleChange} placeholder="z.B. react, api, tutorial" />
      </div>

      <div className="form-group checkbox-row">
        <input
          type="checkbox"
          name="is_public"
          id="is_public"
          checked={form.is_public}
          onChange={handleChange}
        />
        <label htmlFor="is_public">Öffentlich sichtbar</label>
      </div>

      <div className="actions">
        <button type="submit" className="btn btn-primary" disabled={saving}>
          {saving ? 'Speichern...' : submitLabel}
        </button>
        <button type="button" className="btn btn-secondary" onClick={() => navigate(-1)}>
          Abbrechen
        </button>
      </div>
    </form>
  )
}
