import React from 'react'
import { CounterProvider, useCounter } from './CounterContext'
function Counter() {
  const { counter, increment, decrement, zero } = useCounter()
  return <main><p>{counter}</p><button onClick={increment}>plus</button><button onClick={decrement}>minus</button><button onClick={zero}>zero</button></main>
}
export default function App() { return <CounterProvider><Counter /></CounterProvider> }
