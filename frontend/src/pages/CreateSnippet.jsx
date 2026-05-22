import { useNavigate } from 'react-router-dom'
import { api } from '../utils/api'
import SnippetForm from '../components/SnippetForm'

export default function CreateSnippet() {
  const navigate = useNavigate()

  const handleCreate = async (data) => {
    const created = await api.createSnippet(data)
    navigate(`/snippet/${created.id}`)
  }

  return (
    <div>
      <h2>Neues Snippet erstellen</h2>
      <SnippetForm onSubmit={handleCreate} submitLabel="Erstellen" />
    </div>
  )
}
