import React from 'react'
import { useCounterStore } from './store'
export default function App() {
  const counter = useCounterStore(state => state.counter)
  const actions = useCounterStore(state => state.actions)
  return <main><p>{counter}</p><button onClick={actions.increment}>plus</button><button onClick={actions.decrement}>minus</button><button onClick={actions.zero}>zero</button></main>
}
