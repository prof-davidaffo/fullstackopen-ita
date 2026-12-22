"""Create progressively developed Redux note examples."""
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile
import json

root = Path(__file__).resolve().parent.parent
for stage in range(0, 6):
    folder = root / 'risorse/redux-notes' / f'part6-{stage}'
    src = folder / 'src'
    src.mkdir(parents=True, exist_ok=True)
    package = {'name': f'redux-notes-{stage}', 'private': True, 'version': '1.0.0', 'type': 'module',
               'scripts': {'dev': 'vite', 'build': 'vite build', 'server': 'json-server --port 3001 db.json'},
               'dependencies': {'react': '^19.1.0', 'react-dom': '^19.1.0', 'react-redux': '^9.2.0', 'redux': '^5.0.1', '@reduxjs/toolkit': '^2.5.0'},
               'devDependencies': {'vite': '^5.4.11', 'json-server': '^1.0.0-beta.3'}}
    (folder / 'package.json').write_text(json.dumps(package, indent=2) + '\n')
    (folder / 'db.json').write_text(json.dumps({'notes': [{'id': '1', 'content': 'Small changes are easier to test', 'important': True}, {'id': '2', 'content': 'Read error messages carefully', 'important': False}]}, indent=2) + '\n')
    (folder / 'index.html').write_text('<!doctype html><html lang="en"><head><meta charset="UTF-8"><title>Notes</title></head><body><div id="root"></div><script type="module" src="/src/main.jsx"></script></body></html>\n')
    (folder / 'README.md').write_text('# Notes with Redux\n\nRun `npm install` and `npm run dev`. ' + ('Start `npm run server` in a second terminal for the JSON API. ' if stage >= 4 else '') + '\n')
    (src / 'main.jsx').write_text("import React from 'react'\nimport { createRoot } from 'react-dom/client'\nimport { Provider } from 'react-redux'\nimport { store } from './store'\nimport App from './App'\ncreateRoot(document.getElementById('root')).render(<Provider store={store}><App /></Provider>)\n")
    if stage < 3:
        store = """import { createStore, combineReducers } from 'redux'
const initial = [{ id: '1', content: 'Small changes are easier to test', important: true }]
function notes(state = initial, action) {
  switch (action.type) {
    case 'ADD': return state.concat(action.payload)
    case 'TOGGLE': return state.map(note => note.id === action.payload ? { ...note, important: !note.important } : note)
    default: return state
  }
}
function filter(state = 'all', action) { return action.type === 'FILTER' ? action.payload : state }
export const store = createStore(combineReducers({ notes, filter }))
export const add = payload => ({ type: 'ADD', payload })
export const toggle = payload => ({ type: 'TOGGLE', payload })
export const setFilter = payload => ({ type: 'FILTER', payload })
"""
    else:
        store = """import { configureStore, createSlice } from '@reduxjs/toolkit'
const notes = createSlice({ name: 'notes', initialState: [{ id: '1', content: 'Small changes are easier to test', important: true }], reducers: {
  add: (state, action) => { state.push(action.payload) },
  toggle: (state, action) => { const note = state.find(item => item.id === action.payload); if (note) note.important = !note.important },
  initialize: (_state, action) => action.payload,
} })
const filter = createSlice({ name: 'filter', initialState: 'all', reducers: { setFilter: (_state, action) => action.payload } })
export const { add, toggle, initialize } = notes.actions
export const { setFilter } = filter.actions
export const store = configureStore({ reducer: { notes: notes.reducer, filter: filter.reducer } })
"""
        if stage >= 5:
            store += """export const fetchNotes = () => async dispatch => { const response = await fetch('http://localhost:3001/notes'); if (!response.ok) throw new Error('Unable to load notes'); dispatch(initialize(await response.json())) }
export const createNote = content => async dispatch => { const response = await fetch('http://localhost:3001/notes', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ content, important: false }) }); if (!response.ok) throw new Error('Unable to save note'); dispatch(add(await response.json())) }
"""
    (src / 'store.js').write_text(store)
    imports = 'add, toggle, setFilter' + (', initialize' if stage == 4 else '') + (', fetchNotes, createNote' if stage >= 5 else '')
    app = f"import React, {{ useEffect, useState }} from 'react'\nimport {{ useSelector, useDispatch }} from 'react-redux'\nimport {{ {imports} }} from './store'\n\n"
    app += """export default function App() {
  const notes = useSelector(state => state.notes)
  const filter = useSelector(state => state.filter)
  const dispatch = useDispatch()
  const [content, setContent] = useState('')
  const [error, setError] = useState('')
"""
    if stage == 4:
        app += "  useEffect(() => { fetch('http://localhost:3001/notes').then(response => response.json()).then(data => dispatch(initialize(data))).catch(() => setError('Unable to load notes')) }, [dispatch])\n"
    elif stage >= 5:
        app += "  useEffect(() => { dispatch(fetchNotes()).catch(() => setError('Unable to load notes')) }, [dispatch])\n"
    app += "  const submit = async event => { event.preventDefault(); if (!content.trim()) return\n"
    if stage == 4:
        app += "    try { const response = await fetch('http://localhost:3001/notes', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ content, important: false }) }); if (!response.ok) throw new Error(); dispatch(add(await response.json())); setContent('') } catch { setError('Unable to save note') }\n"
    elif stage >= 5:
        app += "    try { await dispatch(createNote(content)); setContent('') } catch { setError('Unable to save note') }\n"
    else:
        app += "    dispatch(add({ id: String(Date.now()), content, important: false })); setContent('')\n"
    app += """  }
  const shown = filter === 'all' ? notes : notes.filter(note => note.important === (filter === 'important'))
  return <main><h1>Notes</h1>{error && <p role="alert">{error}</p>}
    <select aria-label="filter" onChange={event => dispatch(setFilter(event.target.value))}><option value="all">all</option><option value="important">important</option><option value="nonimportant">nonimportant</option></select>
    <ul>{shown.map(note => <li key={note.id} onClick={() => dispatch(toggle(note.id))}>{note.important ? <strong>{note.content}</strong> : note.content}</li>)}</ul>
    <form onSubmit={submit}><input value={content} onChange={event => setContent(event.target.value)} /><button type="submit">save</button></form>
  </main>
}
"""
    (src / 'App.jsx').write_text(app)
    out = root / 'static/static/risorse/redux-notes'
    out.mkdir(parents=True, exist_ok=True)
    with ZipFile(out / f'part6-{stage}.zip', 'w', ZIP_DEFLATED) as archive:
        for path in sorted(folder.rglob('*')):
            if path.is_file() and not {'node_modules', 'dist'} & set(path.relative_to(folder).parts):
                archive.write(path, Path(folder.name) / path.relative_to(folder))
