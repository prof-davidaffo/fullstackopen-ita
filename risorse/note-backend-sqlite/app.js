const express = require('express')
const bcrypt = require('bcryptjs')
const jwt = require('jsonwebtoken')
const db = require('./database')
const app = express()
if (!process.env.SECRET) throw new Error('Configura SECRET in .env')
app.use(require('cors')())
app.use(express.json())

const noteJson = row => ({ id: String(row.id), content: row.content, important: Boolean(row.important), user: row.user_id == null ? null : String(row.user_id) })
const userJson = row => ({ id: String(row.id), username: row.username, name: row.name })
app.get('/api/notes', (request, response) => response.json(db.prepare('SELECT * FROM notes').all().map(noteJson)))
app.get('/api/notes/:id', (request, response) => {
  const note = db.prepare('SELECT * FROM notes WHERE id = ?').get(request.params.id)
  if (!note) return response.status(404).end()
  response.json(noteJson(note))
})
app.post('/api/notes', (request, response) => {
  const match = (request.get('authorization') || '').match(/^Bearer (.+)$/i)
  if (!match) return response.status(401).json({ error: 'token missing' })
  let token
  try { token = jwt.verify(match[1], process.env.SECRET) } catch { return response.status(401).json({ error: 'invalid token' }) }
  const user = db.prepare('SELECT * FROM users WHERE id = ?').get(token.id)
  if (!user) return response.status(401).json({ error: 'invalid user' })
  const { content, important = false } = request.body
  if (typeof content !== 'string' || content.trim().length < 5) return response.status(400).json({ error: 'content too short' })
  const result = db.prepare('INSERT INTO notes (content, important, user_id) VALUES (?, ?, ?)').run(content, important ? 1 : 0, user.id)
  response.status(201).json(noteJson(db.prepare('SELECT * FROM notes WHERE id = ?').get(result.lastInsertRowid)))
})
app.put('/api/notes/:id', (request, response) => {
  const { content, important } = request.body
  if (typeof content !== 'string' || content.trim().length < 5) return response.status(400).json({ error: 'content too short' })
  const result = db.prepare('UPDATE notes SET content = ?, important = ? WHERE id = ?').run(content, important ? 1 : 0, request.params.id)
  if (!result.changes) return response.status(404).end()
  response.json(noteJson(db.prepare('SELECT * FROM notes WHERE id = ?').get(request.params.id)))
})
app.delete('/api/notes/:id', (request, response) => {
  db.prepare('DELETE FROM notes WHERE id = ?').run(request.params.id)
  response.status(204).end()
})
app.get('/api/users', (request, response) => response.json(db.prepare('SELECT * FROM users').all().map(userJson)))
app.post('/api/users', async (request, response, next) => {
  try {
    const { username, name, password } = request.body
    if (typeof username !== 'string' || username.length < 3 || typeof password !== 'string' || password.length < 3) return response.status(400).json({ error: 'username or password too short' })
    const hash = await bcrypt.hash(password, 10)
    const result = db.prepare('INSERT INTO users (username, name, password_hash) VALUES (?, ?, ?)').run(username, name || null, hash)
    response.status(201).json(userJson(db.prepare('SELECT * FROM users WHERE id = ?').get(result.lastInsertRowid)))
  } catch (error) {
    if (error.code === 'ERR_SQLITE_ERROR' && /UNIQUE/.test(error.message)) return response.status(400).json({ error: 'username already exists' })
    next(error)
  }
})
app.post('/api/login', async (request, response, next) => {
  try {
    const user = db.prepare('SELECT * FROM users WHERE username = ?').get(request.body.username || '')
    if (!user || !await bcrypt.compare(request.body.password || '', user.password_hash)) return response.status(401).json({ error: 'invalid credentials' })
    response.json({ token: jwt.sign({ id: String(user.id), username: user.username }, process.env.SECRET), username: user.username, name: user.name })
  } catch (error) { next(error) }
})
if (process.env.NODE_ENV === 'test') {
  app.post('/api/testing/reset', (request, response) => {
    db.exec('DELETE FROM notes; DELETE FROM users;')
    response.status(204).end()
  })
}
app.use((request, response) => response.status(404).json({ error: 'unknown endpoint' }))
app.use((error, request, response, next) => { console.error(error); response.status(500).json({ error: 'server error' }) })
module.exports = app
