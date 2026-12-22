"""Create progressively developed Zustand note examples."""
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile
import json

root = Path(__file__).resolve().parent.parent
for stage in range(1, 7):
    folder = root / 'risorse/zustand-notes' / f'part6-{stage}'
    src = folder / 'src'
    src.mkdir(parents=True, exist_ok=True)
    package = {'name': f'zustand-notes-{stage}', 'private': True, 'version': '1.0.0', 'type': 'module',
               'scripts': {'dev': 'vite', 'build': 'vite build', 'server': 'json-server --port 3001 db.json'},
               'dependencies': {'react': '^19.1.0', 'react-dom': '^19.1.0', 'zustand': '^5.0.2'},
               'devDependencies': {'vite': '^5.4.11', 'json-server': '^1.0.0-beta.3'}}
    if stage >= 6:
        package['scripts']['test'] = 'vitest run'
        package['devDependencies']['vitest'] = '^2.1.9'
        (src / 'store.test.js').write_text("""import { beforeEach, expect, test } from 'vitest'
import { useNoteStore } from './store'
beforeEach(() => useNoteStore.setState({ notes: [], filter: 'all' }))
test('filter state can be updated', () => {
  useNoteStore.getState().setFilter('important')
  expect(useNoteStore.getState().filter).toBe('important')
})
""")
    (folder / 'package.json').write_text(json.dumps(package, indent=2) + '\n')
    (folder / 'db.json').write_text(json.dumps({'notes': [{'id': '1', 'content': 'Small changes are easier to test', 'important': True}, {'id': '2', 'content': 'Read error messages carefully', 'important': False}]}, indent=2) + '\n')
    (folder / 'index.html').write_text('<!doctype html><html lang="en"><head><meta charset="UTF-8"><title>Notes</title></head><body><div id="root"></div><script type="module" src="/src/main.jsx"></script></body></html>\n')
    (folder / 'README.md').write_text('# Notes with Zustand\n\nRun `npm install` and `npm run dev`. ' + ('Start `npm run server` in another terminal for the JSON API. ' if stage >= 4 else '') + ('Run `npm test` for the store test.' if stage >= 6 else '') + '\n')
    (src / 'main.jsx').write_text("import React from 'react'\nimport { createRoot } from 'react-dom/client'\nimport App from './App'\ncreateRoot(document.getElementById('root')).render(<App />)\n")
    store = """import { create } from 'zustand'

export const useNoteStore = create((set, get) => ({
  notes: [{ id: '1', content: 'Small changes are easier to test', important: true }],
  filter: 'all',
  setFilter: filter => set({ filter }),
"""
    if stage >= 5:
        store += """  initialize: async () => { const response = await fetch('http://localhost:3001/notes'); if (!response.ok) throw new Error('Unable to load notes'); set({ notes: await response.json() }) },
  createNote: async content => { const response = await fetch('http://localhost:3001/notes', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ content, important: false }) }); if (!response.ok) throw new Error('Unable to save note'); const note = await response.json(); set({ notes: get().notes.concat(note) }) },
"""
    elif stage == 4:
        store += "  createNote: note => set(state => ({ notes: state.notes.concat(note) })),\n"
    else:
        store += "  createNote: content => set(state => ({ notes: state.notes.concat({ id: String(Date.now()), content, important: false }) })),\n"
    if stage == 4:
        store += "  setNotes: notes => set({ notes }),\n"
    if stage >= 5:
        store += """  toggle: async id => { const note = get().notes.find(item => item.id === id); if (!note) return; const response = await fetch(`http://localhost:3001/notes/${id}`, { method: 'PUT', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ ...note, important: !note.important }) }); if (!response.ok) throw new Error('Unable to update note'); const updated = await response.json(); set(state => ({ notes: state.notes.map(item => item.id === id ? updated : item) })) }
"""
    else:
        store += "  toggle: id => set(state => ({ notes: state.notes.map(note => note.id === id ? { ...note, important: !note.important } : note) }))\n"
    store += """}))
export const useNotes = () => {
  const notes = useNoteStore(state => state.notes)
  const filter = useNoteStore(state => state.filter)
  return filter === 'all' ? notes : notes.filter(note => note.important === (filter === 'important'))
}
"""
    (src / 'store.js').write_text(store)
    app = """import React, { useEffect, useState } from 'react'
import { useNotes, useNoteStore } from './store'

export default function App() {
  const notes = useNotes()
  const createNote = useNoteStore(state => state.createNote)
  const toggle = useNoteStore(state => state.toggle)
  const setFilter = useNoteStore(state => state.setFilter)
  const [content, setContent] = useState('')
  const [error, setError] = useState('')
"""
    if stage == 4:
        app += "  useEffect(() => { fetch('http://localhost:3001/notes').then(response => response.json()).then(notes => useNoteStore.getState().setNotes(notes)).catch(() => setError('Unable to load notes')) }, [])\n"
    if stage >= 5:
        app += "  useEffect(() => { useNoteStore.getState().initialize().catch(() => setError('Unable to load notes')) }, [])\n"
    app += """  const submit = async event => {
    event.preventDefault()
    if (!content.trim()) return
"""
    if stage == 4:
        app += "    try { const response = await fetch('http://localhost:3001/notes', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ content, important: false }) }); if (!response.ok) throw new Error('Unable to save'); createNote(await response.json()); setContent('') } catch { setError('Unable to save note') }\n"
    else:
        app += "    try { await createNote(content); setContent('') } catch { setError('Unable to save note') }\n"
    app += """
  }
  return <main><h1>Notes</h1>{error && <p role="alert">{error}</p>}
"""
    if stage >= 3:
        app += """    <select aria-label="filter" onChange={event => setFilter(event.target.value)}><option value="all">all</option><option value="important">important</option><option value="nonimportant">nonimportant</option></select>
"""
    app += """    <ul>{notes.map(note => <li key={note.id} onClick={() => Promise.resolve(toggle(note.id)).catch(() => setError('Unable to update note'))}>{note.important ? <strong>{note.content}</strong> : note.content}</li>)}</ul>
    <form onSubmit={submit}><input value={content} onChange={event => setContent(event.target.value)} /><button type="submit">save</button></form>
  </main>
}
"""
    (src / 'App.jsx').write_text(app)
    out = root / 'static/static/risorse/zustand-notes'
    out.mkdir(parents=True, exist_ok=True)
    with ZipFile(out / f'part6-{stage}.zip', 'w', ZIP_DEFLATED) as archive:
        for path in sorted(folder.rglob('*')):
            if path.is_file() and not {'node_modules', 'dist'} & set(path.relative_to(folder).parts):
                archive.write(path, Path(folder.name) / path.relative_to(folder))
