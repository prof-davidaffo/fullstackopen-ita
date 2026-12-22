const express = require('express')
const app = express()
app.use(express.json())
app.use((request, response, next) => {
  console.log(request.method, request.path, request.body)
  next()
})
app.use(require('cors')())
app.use(express.static('dist'))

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
app.put('/api/notes/:id', (request, response) => {
  const index = notes.findIndex(item => item.id === request.params.id)
  if (index < 0) return response.status(404).end()
  const { content, important } = request.body || {}
  if (typeof content !== 'string' || !content.trim()) return response.status(400).json({ error: 'content missing' })
  const note = { id: request.params.id, content, important: Boolean(important) }
  notes = notes.map((item, i) => i === index ? note : item)
  response.json(note)
})
app.use((request, response) => response.status(404).json({ error: 'unknown endpoint' }))

const port = process.env.PORT || 3001
app.listen(port, () => console.log(`Server in ascolto sulla porta ${port}`))
