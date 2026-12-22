import { createStore, combineReducers } from 'redux'
const initial = [{ id: '1', content: 'Small changes are easier to test', important: true }]
function notes(state = initial, action) {
  switch (action.type) {
    case 'ADD': return state.concat(action.payload)
    case 'TOGGLE': return state.map(note => note.id === action.payload ? { ...note, important: !note.important } : note)
    default: return state
  }
}
function filter(state = 'all', action) { return action.type === 'FILTER' ? action.payload : state }
export const store = createStore(combineReducers({ notes, filter }))
export const add = payload => ({ type: 'ADD', payload })
export const toggle = payload => ({ type: 'TOGGLE', payload })
export const setFilter = payload => ({ type: 'FILTER', payload })
