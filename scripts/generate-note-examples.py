"""Generate independent versions of the notes example for part 2."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
import json

root = Path(__file__).resolve().parent.parent
source = root / 'risorse/note-parte2'
archives = root / 'static/static/risorse/note-parte2'
source.mkdir(parents=True, exist_ok=True)
archives.mkdir(parents=True, exist_ok=True)
initial = [
    {'id': '1', 'content': 'HTML descrive la struttura della pagina', 'important': True},
    {'id': '2', 'content': 'Il browser esegue il codice JavaScript', 'important': False},
    {'id': '3', 'content': 'Le richieste HTTP collegano client e server', 'important': True},
]

for stage in range(1, 9):
    directory = source / f'part2-{stage}'
    (directory / 'src').mkdir(parents=True, exist_ok=True)
    package = {'name': f'note-part2-{stage}', 'version': '1.0.0', 'private': True,
               'type': 'module', 'scripts': {'dev': 'vite', 'build': 'vite build',
               'server': 'json-server --port 3001 db.json'},
               'dependencies': {'axios': '^1.7.9', 'react': '^18.3.1', 'react-dom': '^18.3.1'},
               'devDependencies': {'vite': '^5.4.11', 'json-server': '^1.0.0-beta.3'}}
    (directory / 'package.json').write_text(json.dumps(package, indent=2) + '\n')
    (directory / 'db.json').write_text(json.dumps({'notes': initial}, ensure_ascii=False, indent=2) + '\n')
    (directory / 'index.html').write_text('<!doctype html><html lang="it"><head><meta charset="UTF-8"><title>Note</title></head><body><div id="root"></div><script type="module" src="/src/main.jsx"></script></body></html>\n')
    (directory / 'src/main.jsx').write_text("import React from 'react'\nimport { createRoot } from 'react-dom/client'\nimport App from './App'\nimport './style.css'\n\ncreateRoot(document.getElementById('root')).render(<App />)\n")
    (directory / 'src/style.css').write_text('body { font-family: sans-serif; }\n.note { color: #555; padding-top: 5px; }\n.error { color: #a00; background: #eee; padding: 10px; }\n')
    imports = "import React, { useState" + (", useEffect" if stage >= 4 else "") + " } from 'react'\n"
    if stage >= 4:
        imports += "import axios from 'axios'\n"
    code = imports + '\nconst initialNotes = ' + json.dumps(initial, ensure_ascii=False) + '\n\n'
    code += 'export default function App() {\n'
    code += f"  const [notes, setNotes] = useState({'[]' if stage >= 4 else 'initialNotes'})\n"
    if stage >= 2:
        code += "  const [content, setContent] = useState('')\n"
    if stage >= 3:
        code += '  const [showAll, setShowAll] = useState(true)\n'
    if stage >= 7:
        code += "  const [error, setError] = useState(null)\n"
    if stage >= 4:
        code += "  useEffect(() => { axios.get('http://localhost:3001/notes').then(response => setNotes(response.data)) }, [])\n"
    if stage >= 2:
        code += '  const addNote = event => {\n    event.preventDefault()\n    if (!content.trim()) return\n'
        if stage >= 5:
            code += "    axios.post('http://localhost:3001/notes', { content, important: false }).then(response => { setNotes(notes.concat(response.data)); setContent('') })\n"
        else:
            code += "    setNotes(notes.concat({ id: String(Date.now()), content, important: false }))\n    setContent('')\n"
        code += '  }\n'
    if stage >= 6:
        code += "  const toggle = note => {\n    axios.put(`http://localhost:3001/notes/${note.id}`, { ...note, important: !note.important })\n      .then(response => setNotes(notes.map(item => item.id === note.id ? response.data : item)))\n"
        if stage >= 7:
            code += "      .catch(() => { setError(`La nota '${note.content}' non è più disponibile`); setNotes(notes.filter(item => item.id !== note.id)); setTimeout(() => setError(null), 5000) })\n"
        else:
            code += "      .catch(() => alert(`La nota '${note.content}' non è più disponibile`))\n"
        code += '  }\n'
    code += "  return <div><h1>Note</h1>\n"
    if stage >= 7:
        code += '    {error && <div className="error">{error}</div>}\n'
    if stage >= 3:
        code += "    <button onClick={() => setShowAll(!showAll)}>mostra {showAll ? 'importanti' : 'tutte'}</button>\n"
    iterable = '(showAll ? notes : notes.filter(note => note.important))' if stage >= 3 else 'notes'
    code += f'    <ul>{{{iterable}.map(note => <li className="note" key={{note.id}}>{{note.content}}'
    if stage >= 6:
        code += " <button onClick={() => toggle(note)}>{note.important ? 'rendi non importante' : 'rendi importante'}</button>"
    code += '</li>)}</ul>\n'
    if stage >= 2:
        code += '    <form onSubmit={addNote}><input value={content} onChange={event => setContent(event.target.value)} /><button type="submit">salva</button></form>\n'
    if stage >= 8:
        code += '    <footer style={{ color: "green", fontStyle: "italic", fontSize: 12 }}>Applicazione di esempio</footer>\n'
    code += '  </div>\n}\n'
    (directory / 'src/App.jsx').write_text(code)
    (directory / 'README.md').write_text(f'# Note: parte 2, versione {stage}\n\nEsegui `npm install` e `npm run dev`. ' + ('In un secondo terminale avvia `npm run server` per fornire le note sulla porta 3001. ' if stage >= 4 else '') + 'Il file `db.json` contiene i dati iniziali.\n')
    with ZipFile(archives / f'part2-{stage}.zip', 'w', ZIP_DEFLATED) as archive:
        for path in sorted(directory.rglob('*')):
            if path.is_file():
                archive.write(path, Path(directory.name) / path.relative_to(directory))
