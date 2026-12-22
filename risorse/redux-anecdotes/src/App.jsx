import React from 'react'
const anecdotes = ['Small changes are easier to test.', 'Read the error message first.', 'Clear names help future readers.']
export default function App() { return <main><h1>Anecdotes</h1><ul>{anecdotes.map(item => <li key={item}>{item}</li>)}</ul></main> }
