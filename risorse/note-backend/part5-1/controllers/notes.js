const router = require('express').Router()
const Note = require('../models/note')
const User = require('../models/user')
const jwt = require('jsonwebtoken')
router.get('/', async (request, response, next) => { try { response.json(await Note.find({}).populate('user', { username: 1, name: 1 })) } catch (error) { next(error) } })
router.get('/:id', async (request, response, next) => {
  try { const note = await Note.findById(request.params.id); if (!note) return response.status(404).end(); response.json(note) } catch (error) { next(error) }
})
router.post('/', async (request, response, next) => {
  try {
    const { content, important = false } = request.body
    const match = (request.get('authorization') || '').match(/^Bearer (.+)$/i)
    if (!match) return response.status(401).json({ error: 'token missing' })
    const decoded = jwt.verify(match[1], process.env.SECRET)
    const user = await User.findById(decoded.id)
    if (!user) return response.status(401).json({ error: 'invalid user' })
    const note = new Note({ content, important, user: user._id })
    const saved = await note.save()
    user.notes = user.notes.concat(saved._id); await user.save()
    response.status(201).json(saved)
  } catch (error) { next(error) }
})
router.put('/:id', async (request, response, next) => {
  try { const updated = await Note.findByIdAndUpdate(request.params.id, { content: request.body.content, important: request.body.important }, { new: true, runValidators: true, context: 'query' }); if (!updated) return response.status(404).end(); response.json(updated) } catch (error) { next(error) }
})
router.delete('/:id', async (request, response, next) => { try { await Note.findByIdAndDelete(request.params.id); response.status(204).end() } catch (error) { next(error) } })
module.exports = router
