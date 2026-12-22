// Suggested Mongoose models for the library exercises.
const mongoose = require('mongoose')

const authorSchema = new mongoose.Schema({
  name: { type: String, required: true, unique: true },
  born: Number,
})

const bookSchema = new mongoose.Schema({
  title: { type: String, required: true },
  published: { type: Number, required: true },
  author: { type: mongoose.Schema.Types.ObjectId, ref: 'Author', required: true },
  genres: [String],
})

module.exports = {
  Author: mongoose.model('Author', authorSchema),
  Book: mongoose.model('Book', bookSchema),
}
