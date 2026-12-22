import React, { useEffect, useState, useRef } from 'react'
import Togglable from './Togglable'
import NoteForm from './NoteForm'
import axios from 'axios'

export default function App() {
  const noteFormRef = useRef()
  const [notes, setNotes] = useState([])
  const [content, setContent] = useState('')
  const [showAll, setShowAll] = useState(true)
  const [error, setError] = useState(null)
  const [username, setUsername] = useState('')
  const [password, setPassword] = useState('')
  const [user, setUser] = useState(null)
  useEffect(() => {
    axios.get('/api/notes').then(response => setNotes(response.data))
      .catch(() => setError('Impossibile caricare le note'))
  }, [])
  useEffect(() => {
    const saved = window.localStorage.getItem('loggedNoteappUser')
    if (saved) {
      try { setUser(JSON.parse(saved)) } catch { window.localStorage.removeItem('loggedNoteappUser') }
    }
  }, [])
  const login = async event => {
    event.preventDefault()
    try {
      const response = await axios.post('/api/login', { username, password })
      setUser(response.data)
      window.localStorage.setItem('loggedNoteappUser', JSON.stringify(response.data))
      setUsername(''); setPassword(''); setError(null)
    } catch { setError('wrong credentials') }
  }
  const addNote = async event => {
    event.preventDefault()
    if (!content.trim()) return
    try {
      const response = await axios.post('/api/notes', { content, important: true }, { headers: { Authorization: `Bearer ${user.token}` } })
      setNotes(notes.concat(response.data)); setContent(''); setError(null); noteFormRef.current.toggleVisibility()
    } catch { setError('Impossibile salvare la nota') }
  }
  const toggle = async note => {
    try {
      const response = await axios.put(`/api/notes/${note.id}`, { ...note, important: !note.important })
      setNotes(notes.map(item => item.id === note.id ? response.data : item))
    } catch { setError('La nota non è più disponibile'); setNotes(notes.filter(item => item.id !== note.id)) }
  }
  return <div><h1>Notes</h1>
    {error && <p role="alert">{error}</p>}
    {user === null ? <Togglable buttonLabel="login"><form onSubmit={login}>
      <label>username <input value={username} onChange={event => setUsername(event.target.value)} /></label>
      <label>password <input type="password" value={password} onChange={event => setPassword(event.target.value)} /></label>
      <button type="submit">login</button>
    </form></Togglable> : <p>{user.name} logged in</p>}
    <button onClick={() => setShowAll(!showAll)}>show {showAll ? 'important' : 'all'}</button>
    <ul>{(showAll ? notes : notes.filter(note => note.important)).map(note => <li key={note.id}>{note.content} <button onClick={() => toggle(note)}>{note.important ? 'make not important' : 'make important'}</button></li>)}</ul>
    {user && <Togglable buttonLabel="new note" ref={noteFormRef}><NoteForm content={content} onChange={event => setContent(event.target.value)} onSubmit={addNote} /></Togglable>}
  </div>
}
