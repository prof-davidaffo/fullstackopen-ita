import React, { useState, useEffect } from 'react'
import axios from 'axios'

const initialNotes = [{"id": "1", "content": "HTML descrive la struttura della pagina", "important": true}, {"id": "2", "content": "Il browser esegue il codice JavaScript", "important": false}, {"id": "3", "content": "Le richieste HTTP collegano client e server", "important": true}]

export default function App() {
  const [notes, setNotes] = useState([])
  const [content, setContent] = useState('')
  const [showAll, setShowAll] = useState(true)
  const [error, setError] = useState(null)
  useEffect(() => { axios.get('http://localhost:3001/notes').then(response => setNotes(response.data)) }, [])
  const addNote = event => {
    event.preventDefault()
    if (!content.trim()) return
    axios.post('http://localhost:3001/notes', { content, important: false }).then(response => { setNotes(notes.concat(response.data)); setContent('') })
  }
  const toggle = note => {
    axios.put(`http://localhost:3001/notes/${note.id}`, { ...note, important: !note.important })
      .then(response => setNotes(notes.map(item => item.id === note.id ? response.data : item)))
      .catch(() => { setError(`La nota '${note.content}' non è più disponibile`); setNotes(notes.filter(item => item.id !== note.id)); setTimeout(() => setError(null), 5000) })
  }
  return <div><h1>Note</h1>
    {error && <div className="error">{error}</div>}
    <button onClick={() => setShowAll(!showAll)}>mostra {showAll ? 'importanti' : 'tutte'}</button>
    <ul>{(showAll ? notes : notes.filter(note => note.important)).map(note => <li className="note" key={note.id}>{note.content} <button onClick={() => toggle(note)}>{note.important ? 'rendi non importante' : 'rendi importante'}</button></li>)}</ul>
    <form onSubmit={addNote}><input value={content} onChange={event => setContent(event.target.value)} /><button type="submit">salva</button></form>
    <footer style={{ color: "green", fontStyle: "italic", fontSize: 12 }}>Applicazione di esempio</footer>
  </div>
}
