import React, { createContext, useContext, useState } from 'react'
const CounterContext = createContext(null)
export function CounterProvider({ children }) {
  const [counter, setCounter] = useState(0)
  const value = { counter, increment: () => setCounter(n => n + 1), decrement: () => setCounter(n => n - 1), zero: () => setCounter(0) }
  return <CounterContext.Provider value={value}>{children}</CounterContext.Provider>
}
export const useCounter = () => useContext(CounterContext)
