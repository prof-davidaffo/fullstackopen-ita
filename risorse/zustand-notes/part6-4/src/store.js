import { create } from 'zustand'

export const useNoteStore = create((set, get) => ({
  notes: [{ id: '1', content: 'Small changes are easier to test', important: true }],
  filter: 'all',
  setFilter: filter => set({ filter }),
  createNote: note => set(state => ({ notes: state.notes.concat(note) })),
  setNotes: notes => set({ notes }),
  toggle: id => set(state => ({ notes: state.notes.map(note => note.id === id ? { ...note, important: !note.important } : note) }))
}))
export const useNotes = () => {
  const notes = useNoteStore(state => state.notes)
  const filter = useNoteStore(state => state.filter)
  return filter === 'all' ? notes : notes.filter(note => note.important === (filter === 'important'))
}
