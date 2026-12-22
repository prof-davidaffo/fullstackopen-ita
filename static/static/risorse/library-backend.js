// Starter data for the library exercises. Implement the GraphQL schema and
// resolvers as described in the chapter; the data is kept in memory at first.
const authors = [
  { name: 'Robert Martin', id: 'a1', born: 1952 },
  { name: 'Martin Fowler', id: 'a2', born: 1963 },
  { name: 'Fyodor Dostoevsky', id: 'a3', born: 1821 },
  { name: 'Joshua Kerievsky', id: 'a4' },
  { name: 'Sandi Metz', id: 'a5' },
]

const books = [
  { title: 'Clean Code', published: 2008, author: 'Robert Martin', id: 'b1', genres: ['refactoring'] },
  { title: 'Agile software development', published: 2002, author: 'Robert Martin', id: 'b2', genres: ['agile', 'patterns', 'design'] },
  { title: 'Refactoring, edition 2', published: 2018, author: 'Martin Fowler', id: 'b3', genres: ['refactoring'] },
  { title: 'Crime and punishment', published: 1866, author: 'Fyodor Dostoevsky', id: 'b4', genres: ['classic', 'crime'] },
  { title: 'The Brothers Karamazov', published: 1880, author: 'Fyodor Dostoevsky', id: 'b5', genres: ['classic', 'fiction'] },
  { title: 'Refactoring to patterns', published: 2008, author: 'Joshua Kerievsky', id: 'b6', genres: ['refactoring', 'patterns'] },
  { title: 'Practical Object-Oriented Design, An Agile Primer Using Ruby', published: 2012, author: 'Sandi Metz', id: 'b7', genres: ['refactoring', 'design'] },
]

module.exports = { authors, books }
