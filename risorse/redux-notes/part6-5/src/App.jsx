import React, { useEffect, useState } from 'react'
import { useSelector, useDispatch } from 'react-redux'
import { add, toggle, setFilter, fetchNotes, createNote } from './store'

export default function App() {
  const notes = useSelector(state => state.notes)
  const filter = useSelector(state => state.filter)
  const dispatch = useDispatch()
  const [content, setContent] = useState('')
  const [error, setError] = useState('')
  useEffect(() => { dispatch(fetchNotes()).catch(() => setError('Unable to load notes')) }, [dispatch])
  const submit = async event => { event.preventDefault(); if (!content.trim()) return
    try { await dispatch(createNote(content)); setContent('') } catch { setError('Unable to save note') }
  }
  const shown = filter === 'all' ? notes : notes.filter(note => note.important === (filter === 'important'))
  return <main><h1>Notes</h1>{error && <p role="alert">{error}</p>}
    <select aria-label="filter" onChange={event => dispatch(setFilter(event.target.value))}><option value="all">all</option><option value="important">important</option><option value="nonimportant">nonimportant</option></select>
    <ul>{shown.map(note => <li key={note.id} onClick={() => dispatch(toggle(note.id))}>{note.important ? <strong>{note.content}</strong> : note.content}</li>)}</ul>
    <form onSubmit={submit}><input value={content} onChange={event => setContent(event.target.value)} /><button type="submit">save</button></form>
  </main>
}
