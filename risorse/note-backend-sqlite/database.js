const { DatabaseSync } = require('node:sqlite')

const testing = process.env.NODE_ENV === 'test'
const file = testing ? (process.env.TEST_DATABASE_PATH || 'notes-test.sqlite') : (process.env.DATABASE_PATH || 'notes.sqlite')
const db = new DatabaseSync(file)
db.exec(`
  PRAGMA foreign_keys = ON;
  CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, username TEXT NOT NULL UNIQUE, name TEXT, password_hash TEXT NOT NULL);
  CREATE TABLE IF NOT EXISTS notes (id INTEGER PRIMARY KEY, content TEXT NOT NULL, important INTEGER NOT NULL DEFAULT 0, user_id INTEGER REFERENCES users(id));
`)
module.exports = db
