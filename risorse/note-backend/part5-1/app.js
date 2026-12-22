require('dotenv').config()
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
app.use('/api/users', require('./controllers/users'))
if (!process.env.SECRET) throw new Error('Configura SECRET in .env')
app.use('/api/login', require('./controllers/login'))
if (process.env.NODE_ENV === 'test') {
  app.post('/api/testing/reset', async (request, response, next) => {
    try { await require('./models/note').deleteMany({}); await require('./models/user').deleteMany({}); response.status(204).end() } catch (error) { next(error) }
  })
}
app.use((request, response) => response.status(404).json({ error: 'unknown endpoint' }))
app.use((error, request, response, next) => {
  if (error.name === 'CastError') return response.status(400).json({ error: 'malformatted id' })
  if (error.name === 'ValidationError') return response.status(400).json({ error: error.message })
  if (error.name === 'JsonWebTokenError') return response.status(401).json({ error: 'invalid token' })
  if (error.code === 11000) return response.status(400).json({ error: 'username already exists' })
  console.error(error); response.status(500).json({ error: 'server error' })
})
module.exports = app
