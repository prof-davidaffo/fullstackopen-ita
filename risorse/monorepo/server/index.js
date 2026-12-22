const express = require('express')
const path = require('node:path')
const app = express()
app.use(express.json())
app.get('/api/ping', (request, response) => response.json({ message: 'pong', time: new Date().toISOString() }))
if (process.env.NODE_ENV === 'production') {
  app.use(express.static(path.join(__dirname, '../client/dist')))
  app.get('*', (request, response) => response.sendFile(path.join(__dirname, '../client/dist/index.html')))
}
app.listen(process.env.PORT || 3001, () => console.log('Server running'))
