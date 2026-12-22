import React from 'react'
export default function NoteForm({ content, onChange, onSubmit }) {
  return <form onSubmit={onSubmit}><input value={content} onChange={onChange} /><button type="submit">save</button></form>
}
