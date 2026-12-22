import React, { useState, useEffect } from 'react'
import axios from 'axios'

const initialNotes = [{"id": "1", "content": "HTML descrive la struttura della pagina", "important": true}, {"id": "2", "content": "Il browser esegue il codice JavaScript", "important": false}, {"id": "3", "content": "Le richieste HTTP collegano client e server", "important": true}]

export default function App() {
  const [notes, setNotes] = useState([])
  const [content, setContent] = useState('')
  const [showAll, setShowAll] = useState(true)
  useEffect(() => { axios.get('http://localhost:3001/notes').then(response => setNotes(response.data)) }, [])
  const addNote = event => {
    event.preventDefault()
    if (!content.trim()) return
    axios.post('http://localhost:3001/notes', { content, important: false }).then(response => { setNotes(notes.concat(response.data)); setContent('') })
  }
  return <div><h1>Note</h1>
    <button onClick={() => setShowAll(!showAll)}>mostra {showAll ? 'importanti' : 'tutte'}</button>
    <ul>{(showAll ? notes : notes.filter(note => note.important)).map(note => <li className="note" key={note.id}>{note.content}</li>)}</ul>
    <form onSubmit={addNote}><input value={content} onChange={event => setContent(event.target.value)} /><button type="submit">salva</button></form>
  </div>
}
