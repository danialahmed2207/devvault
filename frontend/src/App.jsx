import { BrowserRouter, Routes, Route, Link } from 'react-router-dom'
import Home from './pages/Home'
import ViewSnippet from './pages/ViewSnippet'
import CreateSnippet from './pages/CreateSnippet'
import EditSnippet from './pages/EditSnippet'
import './App.css'

function App() {
  return (
    <BrowserRouter>
      <nav className="navbar">
        <div className="nav-container">
          <Link to="/" className="logo">🛡️ DevVault</Link>
          <Link to="/new" className="btn-primary">+ Neues Snippet</Link>
        </div>
      </nav>
      <main className="main">
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/snippet/:id" element={<ViewSnippet />} />
          <Route path="/new" element={<CreateSnippet />} />
          <Route path="/snippet/:id/edit" element={<EditSnippet />} />
        </Routes>
      </main>
    </BrowserRouter>
  )
}

export default App
