process.env.TEST_DATABASE_PATH = ':memory:'
process.env.SECRET = 'test-secret'
const { test, after } = require('node:test')
const assert = require('node:assert/strict')
const request = require('supertest')
const app = require('../app')
const db = require('../database')

test('utente autenticato crea, aggiorna e legge una nota', async () => {
  await request(app).post('/api/testing/reset').expect(204)
  await request(app).post('/api/users').send({ username: 'ada', name: 'Ada', password: 'segreto' }).expect(201)
  const login = await request(app).post('/api/login').send({ username: 'ada', password: 'segreto' }).expect(200)
  await request(app).post('/api/notes').send({ content: 'senza token' }).expect(401)
  const created = await request(app).post('/api/notes').set('Authorization', `Bearer ${login.body.token}`).send({ content: 'una nota', important: true }).expect(201)
  assert.equal(created.body.important, true)
  await request(app).put(`/api/notes/${created.body.id}`).send({ content: 'una nota', important: false }).expect(200)
  const result = await request(app).get(`/api/notes/${created.body.id}`).expect(200)
  assert.equal(result.body.important, false)
})
after(() => db.close())
