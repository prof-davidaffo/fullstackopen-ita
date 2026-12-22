const base = 'http://localhost:3001/notes'
export const getNotes = async () => { const response = await fetch(base); if (!response.ok) throw new Error('Unable to load notes'); return response.json() }
export const addNote = async content => { const response = await fetch(base, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ content, important: false }) }); if (!response.ok) throw new Error('Unable to save note'); return response.json() }
export const updateNote = async note => { const response = await fetch(`${base}/${note.id}`, { method: 'PUT', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ ...note, important: !note.important }) }); if (!response.ok) throw new Error('Unable to update note'); return response.json() }
