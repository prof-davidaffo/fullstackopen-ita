import { create } from 'zustand'

export const useNoteStore = create((set, get) => ({
  notes: [{ id: '1', content: 'Small changes are easier to test', important: true }],
  filter: 'all',
  setFilter: filter => set({ filter }),
  initialize: async () => { const response = await fetch('http://localhost:3001/notes'); if (!response.ok) throw new Error('Unable to load notes'); set({ notes: await response.json() }) },
  createNote: async content => { const response = await fetch('http://localhost:3001/notes', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ content, important: false }) }); if (!response.ok) throw new Error('Unable to save note'); const note = await response.json(); set({ notes: get().notes.concat(note) }) },
  toggle: async id => { const note = get().notes.find(item => item.id === id); if (!note) return; const response = await fetch(`http://localhost:3001/notes/${id}`, { method: 'PUT', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ ...note, important: !note.important }) }); if (!response.ok) throw new Error('Unable to update note'); const updated = await response.json(); set(state => ({ notes: state.notes.map(item => item.id === id ? updated : item) })) }
}))
export const useNotes = () => {
  const notes = useNoteStore(state => state.notes)
  const filter = useNoteStore(state => state.filter)
  return filter === 'all' ? notes : notes.filter(note => note.important === (filter === 'important'))
}
