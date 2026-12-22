import React, { useEffect, useState } from 'react'
import { getNotes, addNote, updateNote } from './service'
import { useNotes } from './useNotes'

export default function App() {
  const [content, setContent] = useState('')
  const [error, setError] = useState('')
  const { notes: result, create, update } = useNotes()
  const notes = result.data || []
  const submit = async event => { event.preventDefault(); if (!content.trim()) return
    try { await create.mutateAsync(content); setContent('') } catch { setError('Unable to save note') }
  }
  const toggle = async note => {
    try { await update.mutateAsync(note) } catch { setError('Unable to update note') }
  }
  return <main><h1>Notes</h1>{error && <p role="alert">{error}</p>}
    <ul>{notes.map(note => <li key={note.id} onClick={() => toggle(note)}>{note.important ? <strong>{note.content}</strong> : note.content}</li>)}</ul>
    <form onSubmit={submit}><input value={content} onChange={event => setContent(event.target.value)} /><button type="submit">save</button></form>
  </main>
}
