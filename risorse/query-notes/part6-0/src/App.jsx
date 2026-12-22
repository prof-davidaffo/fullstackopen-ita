import React, { useEffect, useState } from 'react'
import { getNotes, addNote, updateNote } from './service'

export default function App() {
  const [content, setContent] = useState('')
  const [error, setError] = useState('')
  const [notes, setNotes] = useState([])
  useEffect(() => { getNotes().then(setNotes).catch(() => setError('Unable to load notes')) }, [])
  const submit = async event => { event.preventDefault(); if (!content.trim()) return
    try { setNotes(notes.concat(await addNote(content))); setContent('') } catch { setError('Unable to save note') }
  }
  const toggle = async note => {
    try { const updated = await updateNote(note); setNotes(notes.map(item => item.id === updated.id ? updated : item)) } catch { setError('Unable to update note') }
  }
  return <main><h1>Notes</h1>{error && <p role="alert">{error}</p>}
    <ul>{notes.map(note => <li key={note.id} onClick={() => toggle(note)}>{note.important ? <strong>{note.content}</strong> : note.content}</li>)}</ul>
    <form onSubmit={submit}><input value={content} onChange={event => setContent(event.target.value)} /><button type="submit">save</button></form>
  </main>
}
