import React, { useState } from 'react'

const initialNotes = [{"id": "1", "content": "HTML descrive la struttura della pagina", "important": true}, {"id": "2", "content": "Il browser esegue il codice JavaScript", "important": false}, {"id": "3", "content": "Le richieste HTTP collegano client e server", "important": true}]

export default function App() {
  const [notes, setNotes] = useState(initialNotes)
  const [content, setContent] = useState('')
  const [showAll, setShowAll] = useState(true)
  const addNote = event => {
    event.preventDefault()
    if (!content.trim()) return
    setNotes(notes.concat({ id: String(Date.now()), content, important: false }))
    setContent('')
  }
  return <div><h1>Note</h1>
    <button onClick={() => setShowAll(!showAll)}>mostra {showAll ? 'importanti' : 'tutte'}</button>
    <ul>{(showAll ? notes : notes.filter(note => note.important)).map(note => <li className="note" key={note.id}>{note.content}</li>)}</ul>
    <form onSubmit={addNote}><input value={content} onChange={event => setContent(event.target.value)} /><button type="submit">salva</button></form>
  </div>
}
