import React, { useEffect, useState } from 'react'
import axios from 'axios'

export default function App() {
  const [notes, setNotes] = useState([])
  const [content, setContent] = useState('')
  const [showAll, setShowAll] = useState(true)
  const [error, setError] = useState(null)
  const [username, setUsername] = useState('')
  const [password, setPassword] = useState('')
  useEffect(() => {
    axios.get('/api/notes').then(response => setNotes(response.data))
      .catch(() => setError('Impossibile caricare le note'))
  }, [])
  const login = event => { event.preventDefault(); console.log('Login form submitted') }
  const addNote = async event => {
    event.preventDefault()
    if (!content.trim()) return
    try {
      const response = await axios.post('/api/notes', { content, important: true })
      setNotes(notes.concat(response.data)); setContent(''); setError(null)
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
    <form onSubmit={login}>
      <label>username <input value={username} onChange={event => setUsername(event.target.value)} /></label>
      <label>password <input type="password" value={password} onChange={event => setPassword(event.target.value)} /></label>
      <button type="submit">login</button>
    </form>
    <button onClick={() => setShowAll(!showAll)}>show {showAll ? 'important' : 'all'}</button>
    <ul>{(showAll ? notes : notes.filter(note => note.important)).map(note => <li key={note.id}>{note.content} <button onClick={() => toggle(note)}>{note.important ? 'make not important' : 'make important'}</button></li>)}</ul>
    <form onSubmit={addNote}><input value={content} onChange={event => setContent(event.target.value)} /><button type="submit">save</button></form>
  </div>
}
