import React, { useState } from 'react'

const initialNotes = [{"id": "1", "content": "HTML descrive la struttura della pagina", "important": true}, {"id": "2", "content": "Il browser esegue il codice JavaScript", "important": false}, {"id": "3", "content": "Le richieste HTTP collegano client e server", "important": true}]

export default function App() {
  const [notes, setNotes] = useState(initialNotes)
  return <div><h1>Note</h1>
    <ul>{notes.map(note => <li className="note" key={note.id}>{note.content}</li>)}</ul>
  </div>
}
