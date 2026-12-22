const router = require('express').Router()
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
