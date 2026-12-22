const mongoose = require('mongoose')
const schema = new mongoose.Schema({
  content: { type: String, required: true, minlength: 5 },
  important: Boolean,
})
schema.set('toJSON', { transform: (_doc, value) => { value.id = value._id.toString(); delete value._id; delete value.__v } })
module.exports = mongoose.model('Note', schema)
