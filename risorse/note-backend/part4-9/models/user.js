const mongoose = require('mongoose')
const schema = new mongoose.Schema({
  username: { type: String, required: true, unique: true, minlength: 3 },
  name: String,
  passwordHash: String,
  notes: [{ type: mongoose.Schema.Types.ObjectId, ref: 'Note' }]
})
schema.set('toJSON', { transform: (_doc, value) => { value.id = value._id.toString(); delete value._id; delete value.__v; delete value.passwordHash } })
module.exports = mongoose.model('User', schema)
