"""Create progressively developed TanStack Query note examples."""
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile
import json

root = Path(__file__).resolve().parent.parent
for stage in range(0, 4):
    folder = root / 'risorse/query-notes' / f'part6-{stage}'
    src = folder / 'src'
    src.mkdir(parents=True, exist_ok=True)
    package = {'name': f'query-notes-{stage}', 'private': True, 'version': '1.0.0', 'type': 'module',
               'scripts': {'dev': 'vite', 'build': 'vite build', 'server': 'json-server --port 3001 db.json'},
               'dependencies': {'react': '^19.1.0', 'react-dom': '^19.1.0', '@tanstack/react-query': '^5.64.0'},
               'devDependencies': {'vite': '^5.4.11', 'json-server': '^1.0.0-beta.3'}}
    (folder / 'package.json').write_text(json.dumps(package, indent=2) + '\n')
    (folder / 'db.json').write_text(json.dumps({'notes': [{'id': '1', 'content': 'Small changes are easier to test', 'important': True}, {'id': '2', 'content': 'Read error messages carefully', 'important': False}]}, indent=2) + '\n')
    (folder / 'index.html').write_text('<!doctype html><html lang="en"><head><meta charset="UTF-8"><title>Notes</title></head><body><div id="root"></div><script type="module" src="/src/main.jsx"></script></body></html>\n')
    (folder / 'README.md').write_text('# Notes with TanStack Query\n\nRun `npm install`, start `npm run server` in one terminal and `npm run dev` in another.\n')
    main = "import React from 'react'\nimport { createRoot } from 'react-dom/client'\nimport App from './App'\n"
    if stage >= 1:
        main += "import { QueryClient, QueryClientProvider } from '@tanstack/react-query'\nconst client = new QueryClient()\ncreateRoot(document.getElementById('root')).render(<QueryClientProvider client={client}><App /></QueryClientProvider>)\n"
    else:
        main += "createRoot(document.getElementById('root')).render(<App />)\n"
    (src / 'main.jsx').write_text(main)
    (src / 'service.js').write_text("""const base = 'http://localhost:3001/notes'
export const getNotes = async () => { const response = await fetch(base); if (!response.ok) throw new Error('Unable to load notes'); return response.json() }
export const addNote = async content => { const response = await fetch(base, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ content, important: false }) }); if (!response.ok) throw new Error('Unable to save note'); return response.json() }
export const updateNote = async note => { const response = await fetch(`${base}/${note.id}`, { method: 'PUT', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ ...note, important: !note.important }) }); if (!response.ok) throw new Error('Unable to update note'); return response.json() }
""")
    if stage >= 3:
        (src / 'useNotes.js').write_text("""import { useMutation, useQuery, useQueryClient } from '@tanstack/react-query'
import { getNotes, addNote, updateNote } from './service'
export function useNotes() {
  const client = useQueryClient()
  const notes = useQuery({ queryKey: ['notes'], queryFn: getNotes })
  const create = useMutation({ mutationFn: addNote, onSuccess: () => client.invalidateQueries({ queryKey: ['notes'] }) })
  const update = useMutation({ mutationFn: updateNote, onSuccess: () => client.invalidateQueries({ queryKey: ['notes'] }) })
  return { notes, create, update }
}
""")
    app = "import React, { useEffect, useState } from 'react'\nimport { getNotes, addNote, updateNote } from './service'\n"
    if stage == 1:
        app += "import { useQuery } from '@tanstack/react-query'\n"
    elif stage == 2:
        app += "import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query'\n"
    elif stage >= 3:
        app += "import { useNotes } from './useNotes'\n"
    app += "\nexport default function App() {\n  const [content, setContent] = useState('')\n  const [error, setError] = useState('')\n"
    if stage == 0:
        app += "  const [notes, setNotes] = useState([])\n  useEffect(() => { getNotes().then(setNotes).catch(() => setError('Unable to load notes')) }, [])\n"
    elif stage == 1:
        app += "  const result = useQuery({ queryKey: ['notes'], queryFn: getNotes })\n  const notes = result.data || []\n"
    elif stage == 2:
        app += "  const client = useQueryClient()\n  const result = useQuery({ queryKey: ['notes'], queryFn: getNotes })\n  const create = useMutation({ mutationFn: addNote, onSuccess: () => client.invalidateQueries({ queryKey: ['notes'] }) })\n  const update = useMutation({ mutationFn: updateNote, onSuccess: () => client.invalidateQueries({ queryKey: ['notes'] }) })\n  const notes = result.data || []\n"
    else:
        app += "  const { notes: result, create, update } = useNotes()\n  const notes = result.data || []\n"
    app += "  const submit = async event => { event.preventDefault(); if (!content.trim()) return\n"
    if stage == 0:
        app += "    try { setNotes(notes.concat(await addNote(content))); setContent('') } catch { setError('Unable to save note') }\n"
    elif stage == 1:
        app += "    try { await addNote(content); await result.refetch(); setContent('') } catch { setError('Unable to save note') }\n"
    else:
        app += "    try { await create.mutateAsync(content); setContent('') } catch { setError('Unable to save note') }\n"
    app += "  }\n  const toggle = async note => {\n"
    if stage == 0:
        app += "    try { const updated = await updateNote(note); setNotes(notes.map(item => item.id === updated.id ? updated : item)) } catch { setError('Unable to update note') }\n"
    elif stage == 1:
        app += "    try { await updateNote(note); await result.refetch() } catch { setError('Unable to update note') }\n"
    else:
        app += "    try { await update.mutateAsync(note) } catch { setError('Unable to update note') }\n"
    app += """  }
  return <main><h1>Notes</h1>{error && <p role="alert">{error}</p>}
    <ul>{notes.map(note => <li key={note.id} onClick={() => toggle(note)}>{note.important ? <strong>{note.content}</strong> : note.content}</li>)}</ul>
    <form onSubmit={submit}><input value={content} onChange={event => setContent(event.target.value)} /><button type="submit">save</button></form>
  </main>
}
"""
    (src / 'App.jsx').write_text(app)
    out = root / 'static/static/risorse/query-notes'
    out.mkdir(parents=True, exist_ok=True)
    with ZipFile(out / f'part6-{stage}.zip', 'w', ZIP_DEFLATED) as archive:
        for path in sorted(folder.rglob('*')):
            if path.is_file() and not {'node_modules', 'dist'} & set(path.relative_to(folder).parts):
                archive.write(path, Path(folder.name) / path.relative_to(folder))
