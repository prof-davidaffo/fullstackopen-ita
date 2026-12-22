"""Create the standalone notes frontend examples for part 5."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
import json

root = Path(__file__).resolve().parent.parent
for stage in range(1, 4):
    folder = root / 'risorse' / 'note-parte5' / f'part5-{stage}'
    src = folder / 'src'
    src.mkdir(parents=True, exist_ok=True)
    package = {'name': f'note-parte5-{stage}', 'private': True, 'version': '1.0.0', 'type': 'module',
               'scripts': {'dev': 'vite', 'build': 'vite build'},
               'dependencies': {'axios': '^1.7.9', 'react': '^18.3.1', 'react-dom': '^18.3.1'},
               'devDependencies': {'vite': '^5.4.11'}}
    (folder / 'package.json').write_text(json.dumps(package, indent=2) + '\n')
    (folder / 'index.html').write_text('<!doctype html><html lang="it"><head><meta charset="UTF-8"><title>Note</title></head><body><div id="root"></div><script type="module" src="/src/main.jsx"></script></body></html>\n')
    (folder / 'vite.config.js').write_text("import { defineConfig } from 'vite'\nexport default defineConfig({ server: { proxy: { '/api': 'http://localhost:3001' } } })\n")
    (folder / 'README.md').write_text('# Note: frontend parte 5\n\nAvvia il backend della parte 4 sulla porta 3001. Esegui `npm install` e `npm run dev`. Il proxy Vite inoltra `/api` al backend; modifica la porta in `vite.config.js` se necessario.\n')
    (src / 'main.jsx').write_text("import React from 'react'\nimport { createRoot } from 'react-dom/client'\nimport App from './App'\ncreateRoot(document.getElementById('root')).render(<App />)\n")
    code = """import React, { useEffect, useState } from 'react'
import axios from 'axios'

export default function App() {
  const [notes, setNotes] = useState([])
  const [content, setContent] = useState('')
  const [showAll, setShowAll] = useState(true)
  const [error, setError] = useState(null)
"""
    code += "  const [username, setUsername] = useState('')\n  const [password, setPassword] = useState('')\n"
    if stage >= 2:
        code += "  const [user, setUser] = useState(null)\n"
    code += """  useEffect(() => {
    axios.get('/api/notes').then(response => setNotes(response.data))
      .catch(() => setError('Impossibile caricare le note'))
  }, [])
"""
    if stage >= 3:
        code += """  useEffect(() => {
    const saved = window.localStorage.getItem('loggedNoteappUser')
    if (saved) {
      try { setUser(JSON.parse(saved)) } catch { window.localStorage.removeItem('loggedNoteappUser') }
    }
  }, [])
"""
    if stage == 1:
        code += "  const login = event => { event.preventDefault(); console.log('Login form submitted') }\n"
    if stage >= 2:
        code += """  const login = async event => {
    event.preventDefault()
    try {
      const response = await axios.post('/api/login', { username, password })
      setUser(response.data)
"""
        if stage >= 3:
            code += "      window.localStorage.setItem('loggedNoteappUser', JSON.stringify(response.data))\n"
        code += """      setUsername(''); setPassword(''); setError(null)
    } catch { setError('wrong credentials') }
  }
"""
    code += """  const addNote = async event => {
    event.preventDefault()
    if (!content.trim()) return
    try {
"""
    config = ", { headers: { Authorization: `Bearer ${user.token}` } }" if stage >= 2 else ''
    code += f"      const response = await axios.post('/api/notes', {{ content, important: true }}{config})\n"
    code += """      setNotes(notes.concat(response.data)); setContent(''); setError(null)
    } catch { setError('Impossibile salvare la nota') }
  }
  const toggle = async note => {
    try {
      const response = await axios.put(`/api/notes/${note.id}`, { ...note, important: !note.important })
      setNotes(notes.map(item => item.id === note.id ? response.data : item))
    } catch { setError('La nota non è più disponibile'); setNotes(notes.filter(item => item.id !== note.id)) }
  }
  return <div><h1>Notes</h1>
    {error && <p role="alert">{error}</p>}
"""
    if stage >= 2:
        code += """    {user === null ? <form onSubmit={login}>
      <label>username <input value={username} onChange={event => setUsername(event.target.value)} /></label>
      <label>password <input type="password" value={password} onChange={event => setPassword(event.target.value)} /></label>
      <button type="submit">login</button>
    </form> : <p>{user.name} logged in</p>}
"""
    else:
        code += """    <form onSubmit={login}>
      <label>username <input value={username} onChange={event => setUsername(event.target.value)} /></label>
      <label>password <input type="password" value={password} onChange={event => setPassword(event.target.value)} /></label>
      <button type="submit">login</button>
    </form>
"""
    code += """    <button onClick={() => setShowAll(!showAll)}>show {showAll ? 'important' : 'all'}</button>
    <ul>{(showAll ? notes : notes.filter(note => note.important)).map(note => <li key={note.id}>{note.content} <button onClick={() => toggle(note)}>{note.important ? 'make not important' : 'make important'}</button></li>)}</ul>
"""
    if stage >= 2:
        code += '    {user && <form onSubmit={addNote}><input value={content} onChange={event => setContent(event.target.value)} /><button type="submit">save</button></form>}\n'
    else:
        code += '    <form onSubmit={addNote}><input value={content} onChange={event => setContent(event.target.value)} /><button type="submit">save</button></form>\n'
    code += '  </div>\n}\n'
    (src / 'App.jsx').write_text(code)
    out = root / 'static/static/risorse/note-parte5'
    out.mkdir(parents=True, exist_ok=True)
    with ZipFile(out / f'part5-{stage}.zip', 'w', ZIP_DEFLATED) as archive:
        for path in sorted(folder.rglob('*')):
            if path.is_file() and not {'node_modules', 'dist'} & set(path.relative_to(folder).parts):
                archive.write(path, Path(folder.name) / path.relative_to(folder))
