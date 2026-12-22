const initialState = { good: 0, ok: 0, bad: 0 }
export default function reducer(state = initialState, action) {
  switch (action.type) {
    case 'GOOD':
    case 'OK':
    case 'BAD':
    case 'RESET':
    default: return state
  }
}
