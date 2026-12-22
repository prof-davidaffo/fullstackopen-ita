import React, { useEffect, useState } from 'react'
import axios from 'axios'
import { Container, Button, TextField, Table, TableBody, TableCell, TableRow } from '@mui/material'
import { Link, Routes, Route, useNavigate, useParams } from 'react-router-dom'

function Note({ notes }) {
  const { id } = useParams()
  const note = notes.find(item => String(item.id) === id)
  return note ? <div><h2>{note.content}</h2><p>{note.important ? 'important' : 'not important'}</p></div> : <p>Nota non trovata</p>
}

function Create({ addNote }) {
  const [content, setContent] = useState('')
  const navigate = useNavigate()
  const submit = async event => {
    event.preventDefault()
    if (await addNote(content)) { setContent(''); navigate('/notes') }
  }
  return <form onSubmit={submit}><TextField label="note" value={content} onChange={event => setContent(event.target.value)} /><Button type="submit" variant="contained">save</Button></form>
}

export default function App() {
  const [notes, setNotes] = useState([])
  const [message, setMessage] = useState('')
  const [user, setUser] = useState(null)
  const [username, setUsername] = useState('')
  const [password, setPassword] = useState('')
  useEffect(() => { axios.get('/api/notes').then(response => setNotes(response.data)).catch(() => setMessage('Impossibile caricare le note')) }, [])
  const login = async event => {
    event.preventDefault()
    try { const response = await axios.post('/api/login', { username, password }); setUser(response.data); setMessage(''); setPassword('') }
    catch { setMessage('wrong credentials') }
  }
  const addNote = async content => {
    if (!content.trim()) return false
    try {
      const config = user ? { headers: { Authorization: `Bearer ${user.token}` } } : {}
      const response = await axios.post('/api/notes', { content, important: true }, config)
      setNotes(notes.concat(response.data)); setMessage('Nota creata'); return true
    } catch { setMessage('Impossibile creare la nota: verifica il login'); return false }
  }
  return <Container><h1>Notes</h1>
    <nav><Link to="/">home</Link> {' | '}<Link to="/notes">notes</Link> {' | '}<Link to="/create">new note</Link></nav>
    {message && <p role="status">{message}</p>}
    <Routes>
      <Route path="/" element={<p>Benvenuto nell'applicazione delle note.</p>} />
      <Route path="/notes" element={<div><h2>Notes</h2>{user ? <p>{user.name} logged in</p> : <form onSubmit={login}><label>username <input value={username} onChange={event => setUsername(event.target.value)} /></label><label>password <input type="password" value={password} onChange={event => setPassword(event.target.value)} /></label><button type="submit">login</button></form>}<Table><TableBody>{notes.map(note => <TableRow key={note.id}><TableCell><Link to={`/notes/${note.id}`}>{note.content}</Link></TableCell><TableCell>{note.important ? "important" : "not important"}</TableCell></TableRow>)}</TableBody></Table></div>} />
      <Route path="/notes/:id" element={<Note notes={notes} />} />
      <Route path="/create" element={<Create addNote={addNote} />} />
    </Routes><footer>Applicazione Note</footer></Container>
}
