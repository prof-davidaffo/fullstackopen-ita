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
