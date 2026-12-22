import { configureStore, createSlice } from '@reduxjs/toolkit'
const notes = createSlice({ name: 'notes', initialState: [{ id: '1', content: 'Small changes are easier to test', important: true }], reducers: {
  add: (state, action) => { state.push(action.payload) },
  toggle: (state, action) => { const note = state.find(item => item.id === action.payload); if (note) note.important = !note.important },
  initialize: (_state, action) => action.payload,
} })
const filter = createSlice({ name: 'filter', initialState: 'all', reducers: { setFilter: (_state, action) => action.payload } })
export const { add, toggle, initialize } = notes.actions
export const { setFilter } = filter.actions
export const store = configureStore({ reducer: { notes: notes.reducer, filter: filter.reducer } })
export const fetchNotes = () => async dispatch => { const response = await fetch('http://localhost:3001/notes'); if (!response.ok) throw new Error('Unable to load notes'); dispatch(initialize(await response.json())) }
export const createNote = content => async dispatch => { const response = await fetch('http://localhost:3001/notes', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ content, important: false }) }); if (!response.ok) throw new Error('Unable to save note'); dispatch(add(await response.json())) }
