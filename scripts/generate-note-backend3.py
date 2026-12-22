"""Create the in-memory Express examples for the first chapters of part 3."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
import json

root = Path(__file__).resolve().parent.parent
for stage in range(1, 4):
    folder = root / 'risorse' / 'note-backend' / f'part3-{stage}'
    folder.mkdir(parents=True, exist_ok=True)
    package = {'name': f'note-backend-3-{stage}', 'version': '1.0.0', 'private': True,
               'scripts': {'start': 'node index.js', 'dev': 'node --watch index.js'},
               'dependencies': {'express': '^4.21.2', 'cors': '^2.8.5'}}
    (folder / 'package.json').write_text(json.dumps(package, indent=2) + '\n')
    code = """const express = require('express')
const app = express()
app.use(express.json())
"""
    if stage >= 2:
        code += """app.use((request, response, next) => {
  console.log(request.method, request.path, request.body)
  next()
})
"""
    if stage >= 3:
        code += "app.use(require('cors')())\napp.use(express.static('dist'))\n"
    code += """
let notes = [
  { id: '1', content: 'Il browser carica la pagina', important: true },
  { id: '2', content: 'Express gestisce le richieste', important: false }
]

app.get('/api/notes', (request, response) => response.json(notes))
app.get('/api/notes/:id', (request, response) => {
  const note = notes.find(item => item.id === request.params.id)
  if (!note) return response.status(404).end()
  response.json(note)
})
app.delete('/api/notes/:id', (request, response) => {
  notes = notes.filter(item => item.id !== request.params.id)
  response.status(204).end()
})
app.post('/api/notes', (request, response) => {
  const { content, important = false } = request.body || {}
  if (typeof content !== 'string' || !content.trim()) return response.status(400).json({ error: 'content missing' })
  const note = { id: String(Math.max(0, ...notes.map(item => Number(item.id))) + 1), content, important }
  notes = notes.concat(note)
  response.status(201).json(note)
})
"""
    if stage >= 3:
        code += """app.put('/api/notes/:id', (request, response) => {
  const index = notes.findIndex(item => item.id === request.params.id)
  if (index < 0) return response.status(404).end()
  const { content, important } = request.body || {}
  if (typeof content !== 'string' || !content.trim()) return response.status(400).json({ error: 'content missing' })
  const note = { id: request.params.id, content, important: Boolean(important) }
  notes = notes.map((item, i) => i === index ? note : item)
  response.json(note)
})
"""
    if stage >= 2:
        code += "app.use((request, response) => response.status(404).json({ error: 'unknown endpoint' }))\n"
    code += "\nconst port = process.env.PORT || 3001\napp.listen(port, () => console.log(`Server in ascolto sulla porta ${port}`))\n"
    (folder / 'index.js').write_text(code)
    (folder / 'README.md').write_text('# Backend delle note: parte 3\n\nEsegui `npm install` e `npm run dev`. Il server ascolta sulla porta 3001. I dati sono mantenuti in memoria e si azzerano al riavvio.\n' + ('\nPer servire anche il frontend, copia la sua build nella cartella `dist`.\n' if stage >= 3 else ''))
    out = root / 'static/static/risorse/note-backend'
    out.mkdir(parents=True, exist_ok=True)
    with ZipFile(out / f'part3-{stage}.zip', 'w', ZIP_DEFLATED) as archive:
        for path in sorted(folder.rglob('*')):
            if path.is_file() and not {'node_modules', 'dist'} & set(path.relative_to(folder).parts):
                archive.write(path, Path(folder.name) / path.relative_to(folder))
