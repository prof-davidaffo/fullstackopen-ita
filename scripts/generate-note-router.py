"""Create standalone routing examples for part 5."""
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile
import json

root = Path(__file__).resolve().parent.parent
for stage in range(10, 13):
    folder = root / 'risorse/note-parte5' / f'part5-{stage}'
    src = folder / 'src'
    src.mkdir(parents=True, exist_ok=True)
    package = {'name': f'note-parte5-{stage}', 'private': True, 'version': '1.0.0', 'type': 'module',
               'scripts': {'dev': 'vite', 'build': 'vite build'},
               'dependencies': {'axios': '^1.7.9', 'react': '^19.1.0', 'react-dom': '^19.1.0', 'react-router-dom': '^6.28.1'},
               'devDependencies': {'vite': '^5.4.11'}}
    if stage == 12:
        package['dependencies'].update({'@mui/material': '^6.4.0', '@emotion/react': '^11.14.0', '@emotion/styled': '^11.14.0'})
    (folder / 'package.json').write_text(json.dumps(package, indent=2) + '\n')
    (folder / 'index.html').write_text('<!doctype html><html lang="it"><head><meta charset="UTF-8"><title>Note</title></head><body><div id="root"></div><script type="module" src="/src/main.jsx"></script></body></html>\n')
    (folder / 'vite.config.js').write_text("import { defineConfig } from 'vite'\nexport default defineConfig({ server: { proxy: { '/api': 'http://localhost:3001' } } })\n")
    (folder / 'README.md').write_text('# Note: navigazione\n\nAvvia il backend della parte 4 sulla porta 3001. Esegui `npm install` e `npm run dev`. Il proxy Vite inoltra `/api` al backend.\n')
    main = "import React from 'react'\nimport { createRoot } from 'react-dom/client'\nimport { BrowserRouter } from 'react-router-dom'\nimport App from './App'\n"
    main += "createRoot(document.getElementById('root')).render(<BrowserRouter><App /></BrowserRouter>)\n"
    (src / 'main.jsx').write_text(main)
    code = """import React, { useEffect, useState } from 'react'
import axios from 'axios'
import { Link, Routes, Route, useNavigate, useParams } from 'react-router-dom'

function Note({ notes }) {
  const { id } = useParams()
  const note = notes.find(item => String(item.id) === id)
  return note ? <div><h2>{note.content}</h2><p>{note.important ? 'important' : 'not important'}</p></div> : <p>Nota non trovata</p>
}

function Create({ addNote }) {
  const [content, setContent] = useState('')
  const navigate = useNavigate()
  const submit = async event => {
    event.preventDefault()
    if (await addNote(content)) { setContent(''); navigate('/notes') }
  }
  return <form onSubmit={submit}><label>note <input value={content} onChange={event => setContent(event.target.value)} /></label><button type="submit">save</button></form>
}

export default function App() {
  const [notes, setNotes] = useState([])
  const [message, setMessage] = useState('')
  const [user, setUser] = useState(null)
  const [username, setUsername] = useState('')
  const [password, setPassword] = useState('')
  useEffect(() => { axios.get('/api/notes').then(response => setNotes(response.data)).catch(() => setMessage('Impossibile caricare le note')) }, [])
  const login = async event => {
    event.preventDefault()
    try { const response = await axios.post('/api/login', { username, password }); setUser(response.data); setMessage(''); setPassword('') }
    catch { setMessage('wrong credentials') }
  }
  const addNote = async content => {
    if (!content.trim()) return false
    try {
      const config = user ? { headers: { Authorization: `Bearer ${user.token}` } } : {}
      const response = await axios.post('/api/notes', { content, important: true }, config)
      setNotes(notes.concat(response.data)); setMessage('Nota creata'); return true
    } catch { setMessage('Impossibile creare la nota: verifica il login'); return false }
  }
  return <main className="container"><h1>Notes</h1>
    <nav><Link to="/">home</Link> {' | '}<Link to="/notes">notes</Link> {' | '}<Link to="/create">new note</Link></nav>
    {message && <p role="status">{message}</p>}
    <Routes>
      <Route path="/" element={<p>Benvenuto nell'applicazione delle note.</p>} />
      <Route path="/notes" element={<div><h2>Notes</h2>{user ? <p>{user.name} logged in</p> : <form onSubmit={login}><label>username <input value={username} onChange={event => setUsername(event.target.value)} /></label><label>password <input type="password" value={password} onChange={event => setPassword(event.target.value)} /></label><button type="submit">login</button></form>}<ul>{notes.map(note => <li key={note.id}><Link to={`/notes/${note.id}`}>{note.content}</Link></li>)}</ul></div>} />
      <Route path="/notes/:id" element={<Note notes={notes} />} />
      <Route path="/create" element={<Create addNote={addNote} />} />
    </Routes><footer>Applicazione Note</footer></main>
}
"""
    if stage == 10:
        code = code.replace("<Route path=\"/notes/:id\" element={<Note notes={notes} />} />", '')
        code = code.replace('<Link to={`/notes/${note.id}`}>{note.content}</Link>', '{note.content}')
        code = code.replace("{user ? <p>{user.name} logged in</p> : <form onSubmit={login}><label>username <input value={username} onChange={event => setUsername(event.target.value)} /></label><label>password <input type=\"password\" value={password} onChange={event => setPassword(event.target.value)} /></label><button type=\"submit\">login</button></form>}", '')
    if stage == 12:
        code = code.replace("import axios from 'axios'", "import axios from 'axios'\nimport { Container, Button, TextField, Table, TableBody, TableCell, TableRow } from '@mui/material'")
        code = code.replace('<main className="container">', '<Container>')
        code = code.replace('</footer></main>', '</footer></Container>')
        code = code.replace('<button type="submit">save</button>', '<Button type="submit" variant="contained">save</Button>')
        code = code.replace('<label>note <input value={content} onChange={event => setContent(event.target.value)} /></label>', '<TextField label="note" value={content} onChange={event => setContent(event.target.value)} />')
        code = code.replace('<ul>{notes.map(note => <li key={note.id}><Link to={`/notes/${note.id}`}>{note.content}</Link></li>)}</ul>', '<Table><TableBody>{notes.map(note => <TableRow key={note.id}><TableCell><Link to={`/notes/${note.id}`}>{note.content}</Link></TableCell><TableCell>{note.important ? "important" : "not important"}</TableCell></TableRow>)}</TableBody></Table>')
    (src / 'App.jsx').write_text(code)
    out = root / 'static/static/risorse/note-parte5'
    out.mkdir(parents=True, exist_ok=True)
    with ZipFile(out / f'part5-{stage}.zip', 'w', ZIP_DEFLATED) as archive:
        for path in sorted(folder.rglob('*')):
            if path.is_file() and not {'node_modules', 'dist'} & set(path.relative_to(folder).parts):
                archive.write(path, Path(folder.name) / path.relative_to(folder))
