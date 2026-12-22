const router = require('express').Router()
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
