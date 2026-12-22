import React, { useEffect, useState } from 'react'
import { useNotes, useNoteStore } from './store'

export default function App() {
  const notes = useNotes()
  const createNote = useNoteStore(state => state.createNote)
  const toggle = useNoteStore(state => state.toggle)
  const setFilter = useNoteStore(state => state.setFilter)
  const [content, setContent] = useState('')
  const [error, setError] = useState('')
  useEffect(() => { useNoteStore.getState().initialize().catch(() => setError('Unable to load notes')) }, [])
  const submit = async event => {
    event.preventDefault()
    if (!content.trim()) return
    try { await createNote(content); setContent('') } catch { setError('Unable to save note') }

  }
  return <main><h1>Notes</h1>{error && <p role="alert">{error}</p>}
    <select aria-label="filter" onChange={event => setFilter(event.target.value)}><option value="all">all</option><option value="important">important</option><option value="nonimportant">nonimportant</option></select>
    <ul>{notes.map(note => <li key={note.id} onClick={() => Promise.resolve(toggle(note.id)).catch(() => setError('Unable to update note'))}>{note.important ? <strong>{note.content}</strong> : note.content}</li>)}</ul>
    <form onSubmit={submit}><input value={content} onChange={event => setContent(event.target.value)} /><button type="submit">save</button></form>
  </main>
}
