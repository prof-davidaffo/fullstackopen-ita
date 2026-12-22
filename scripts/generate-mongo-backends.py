"""Create the MongoDB notes backends used in the original course track."""
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile
import json

root = Path(__file__).resolve().parent.parent
stages = [(3, n) for n in range(4, 8)] + [(4, n) for n in range(1, 10)] + [(5, 1)]
for part, stage in stages:
    folder = root / 'risorse/note-backend' / f'part{part}-{stage}'
    (folder / 'models').mkdir(parents=True, exist_ok=True)
    (folder / 'controllers').mkdir(parents=True, exist_ok=True)
    is_part4 = part >= 4
    users = part == 5 or (part == 4 and stage >= 7)
    references = part == 5 or (part == 4 and stage >= 8)
    auth = part == 5 or (part == 4 and stage >= 9)
    package = {'name': f'note-backend-{part}-{stage}', 'version': '1.0.0', 'private': True,
               'scripts': {'start': 'node index.js', 'dev': 'node --watch index.js', 'start:test': 'NODE_ENV=test node index.js'},
               'dependencies': {'express': '^4.21.2', 'mongoose': '^8.9.4', 'cors': '^2.8.5', 'dotenv': '^16.4.7', 'bcryptjs': '^2.4.3', 'jsonwebtoken': '^9.0.2'}}
    if is_part4:
        package['scripts']['test'] = 'NODE_ENV=test node --test'
        package['devDependencies'] = {'supertest': '^7.0.0'}
    (folder / 'package.json').write_text(json.dumps(package, indent=2) + '\n')
    (folder / '.env.example').write_text('MONGODB_URI=mongodb://127.0.0.1:27017/notes\nTEST_MONGODB_URI=mongodb://127.0.0.1:27017/notes_test\nSECRET=sostituisci-con-un-segreto-casuale\nPORT=3001\n')
    (folder / 'README.md').write_text('# Backend delle note con MongoDB\n\nCopia `.env.example` in `.env`, configura MongoDB e imposta un segreto personale. Esegui `npm install` e `npm run dev`. Il database di test deve essere separato da quello di sviluppo.\n' + ('\nAvvia `npm test` con il database di test disponibile.\n' if is_part4 else '') + ('\nPer i test end-to-end usa `npm run start:test`; la route di reset è abilitata soltanto in modalità test.\n' if part == 5 else ''))
    (folder / 'index.js').write_text("require('dotenv').config()\nconst app = require('./app')\nconst port = process.env.PORT || 3001\napp.listen(port, () => console.log(`Server in ascolto sulla porta ${port}`))\n")
    (folder / 'models/note.js').write_text("""const mongoose = require('mongoose')
const schema = new mongoose.Schema({
  content: { type: String, required: true, minlength: 5 },
  important: Boolean,
""" + ("  user: { type: mongoose.Schema.Types.ObjectId, ref: 'User' },\n" if references else '') + """})
schema.set('toJSON', { transform: (_doc, value) => { value.id = value._id.toString(); delete value._id; delete value.__v } })
module.exports = mongoose.model('Note', schema)
""")
    if users:
        (folder / 'models/user.js').write_text("""const mongoose = require('mongoose')
const schema = new mongoose.Schema({
  username: { type: String, required: true, unique: true, minlength: 3 },
  name: String,
  passwordHash: String,
  notes: [{ type: mongoose.Schema.Types.ObjectId, ref: 'Note' }]
})
schema.set('toJSON', { transform: (_doc, value) => { value.id = value._id.toString(); delete value._id; delete value.__v; delete value.passwordHash } })
module.exports = mongoose.model('User', schema)
""")
    notes = """const router = require('express').Router()
const Note = require('../models/note')
"""
    if users:
        notes += "const User = require('../models/user')\n"
    if auth:
        notes += "const jwt = require('jsonwebtoken')\n"
    query = "Note.find({}).populate('user', { username: 1, name: 1 })" if references else 'Note.find({})'
    notes += f"router.get('/', async (request, response, next) => {{ try {{ response.json(await {query}) }} catch (error) {{ next(error) }} }})\n"
    notes += """router.get('/:id', async (request, response, next) => {
  try { const note = await Note.findById(request.params.id); if (!note) return response.status(404).end(); response.json(note) } catch (error) { next(error) }
})
router.post('/', async (request, response, next) => {
  try {
    const { content, important = false } = request.body
"""
    if auth:
        notes += """    const match = (request.get('authorization') || '').match(/^Bearer (.+)$/i)
    if (!match) return response.status(401).json({ error: 'token missing' })
    const decoded = jwt.verify(match[1], process.env.SECRET)
    const user = await User.findById(decoded.id)
    if (!user) return response.status(401).json({ error: 'invalid user' })
"""
    elif references:
        notes += """    const user = await User.findById(request.body.userId)
    if (!user) return response.status(400).json({ error: 'user missing' })
"""
    notes += '    const note = new Note({ content, important' + (', user: user._id' if references else '') + ' })\n    const saved = await note.save()\n'
    if references:
        notes += '    user.notes = user.notes.concat(saved._id); await user.save()\n'
    notes += """    response.status(201).json(saved)
  } catch (error) { next(error) }
})
router.put('/:id', async (request, response, next) => {
  try { const updated = await Note.findByIdAndUpdate(request.params.id, { content: request.body.content, important: request.body.important }, { new: true, runValidators: true, context: 'query' }); if (!updated) return response.status(404).end(); response.json(updated) } catch (error) { next(error) }
})
router.delete('/:id', async (request, response, next) => { try { await Note.findByIdAndDelete(request.params.id); response.status(204).end() } catch (error) { next(error) } })
module.exports = router
"""
    (folder / 'controllers/notes.js').write_text(notes)
    if users:
        (folder / 'controllers/users.js').write_text("""const router = require('express').Router()
const bcrypt = require('bcryptjs')
const User = require('../models/user')
router.get('/', async (request, response, next) => { try { response.json(await User.find({}).populate('notes', { content: 1, important: 1 })) } catch (error) { next(error) } })
router.post('/', async (request, response, next) => {
  try {
    const { username, name, password } = request.body
    if (typeof password !== 'string' || password.length < 3) return response.status(400).json({ error: 'password too short' })
    const passwordHash = await bcrypt.hash(password, 10)
    const user = new User({ username, name, passwordHash })
    response.status(201).json(await user.save())
  } catch (error) { next(error) }
})
module.exports = router
""")
    if auth:
        (folder / 'controllers/login.js').write_text("""const router = require('express').Router()
const bcrypt = require('bcryptjs')
const jwt = require('jsonwebtoken')
const User = require('../models/user')
router.post('/', async (request, response, next) => {
  try {
    const user = await User.findOne({ username: request.body.username })
    if (!user || !await bcrypt.compare(request.body.password || '', user.passwordHash)) return response.status(401).json({ error: 'invalid credentials' })
    const token = jwt.sign({ username: user.username, id: user.id }, process.env.SECRET)
    response.json({ token, username: user.username, name: user.name })
  } catch (error) { next(error) }
})
module.exports = router
""")
    app = """require('dotenv').config()
const express = require('express')
const mongoose = require('mongoose')
const app = express()
const uri = process.env.NODE_ENV === 'test' ? process.env.TEST_MONGODB_URI : process.env.MONGODB_URI
if (!uri) throw new Error('Configura MONGODB_URI e TEST_MONGODB_URI in .env')
mongoose.connect(uri).catch(error => { console.error(error); process.exitCode = 1 })
app.use(require('cors')())
app.use(express.json())
app.use(express.static('dist'))
app.use('/api/notes', require('./controllers/notes'))
"""
    if users:
        app += "app.use('/api/users', require('./controllers/users'))\n"
    if auth:
        app += "if (!process.env.SECRET) throw new Error('Configura SECRET in .env')\napp.use('/api/login', require('./controllers/login'))\n"
    if part == 5:
        app += """if (process.env.NODE_ENV === 'test') {
  app.post('/api/testing/reset', async (request, response, next) => {
    try { await require('./models/note').deleteMany({}); await require('./models/user').deleteMany({}); response.status(204).end() } catch (error) { next(error) }
  })
}
"""
    app += """app.use((request, response) => response.status(404).json({ error: 'unknown endpoint' }))
app.use((error, request, response, next) => {
  if (error.name === 'CastError') return response.status(400).json({ error: 'malformatted id' })
  if (error.name === 'ValidationError') return response.status(400).json({ error: error.message })
  if (error.name === 'JsonWebTokenError') return response.status(401).json({ error: 'invalid token' })
  if (error.code === 11000) return response.status(400).json({ error: 'username already exists' })
  console.error(error); response.status(500).json({ error: 'server error' })
})
module.exports = app
"""
    (folder / 'app.js').write_text(app)
    if is_part4:
        (folder / 'tests').mkdir(exist_ok=True)
        (folder / 'tests/notes.test.js').write_text("""const { test, after } = require('node:test')
const assert = require('node:assert/strict')
const mongoose = require('mongoose')
const request = require('supertest')
const app = require('../app')
test('le note sono restituite come JSON', async () => {
  const response = await request(app).get('/api/notes').expect(200).expect('Content-Type', /json/)
  assert.ok(Array.isArray(response.body))
})
after(async () => { await mongoose.connection.close() })
""")
    out = root / 'static/static/risorse/note-backend'
    out.mkdir(parents=True, exist_ok=True)
    with ZipFile(out / f'part{part}-{stage}.zip', 'w', ZIP_DEFLATED) as archive:
        for path in sorted(folder.rglob('*')):
            if path.is_file() and not {'node_modules', 'dist'} & set(path.relative_to(folder).parts):
                archive.write(path, Path(folder.name) / path.relative_to(folder))
