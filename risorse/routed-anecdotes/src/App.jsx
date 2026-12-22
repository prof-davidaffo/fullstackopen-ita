import React, { useState } from 'react'
import { BrowserRouter, Link, Routes, Route, useNavigate, useParams } from 'react-router-dom'

const initial = [
  { id: '1', content: 'Small changes are easier to test.', author: 'Ada', info: 'https://example.com/ada', votes: 0 },
  { id: '2', content: 'Read the error message first.', author: 'Grace', info: 'https://example.com/grace', votes: 0 },
]

function Anecdote({ items }) {
  const { id } = useParams()
  const item = items.find(a => a.id === id)
  return item ? <div><h2>{item.content}</h2><p>{item.author}</p><p>{item.votes} votes</p><a href={item.info}>more</a></div> : <p>Anecdote not found</p>
}

function Create({ add }) {
  const [content, setContent] = useState('')
  const [author, setAuthor] = useState('')
  const [info, setInfo] = useState('')
  const navigate = useNavigate()
  const submit = event => {
    event.preventDefault()
    if (!content.trim()) return
    add({ content, author, info }); navigate('/')
  }
  return <form onSubmit={submit}>
    <label>content <input value={content} onChange={event => setContent(event.target.value)} /></label>
    <label>author <input value={author} onChange={event => setAuthor(event.target.value)} /></label>
    <label>url <input value={info} onChange={event => setInfo(event.target.value)} /></label>
    <button type="submit">create</button>
  </form>
}

export default function App() {
  const [items, setItems] = useState(initial)
  const add = item => setItems(current => current.concat({ ...item, id: String(Date.now()), votes: 0 }))
  return <BrowserRouter><main><h1>Anecdotes</h1><nav><Link to="/">anecdotes</Link> | <Link to="/create">create new</Link> | <Link to="/about">about</Link></nav>
    <Routes>
      <Route path="/" element={<ul>{items.map(item => <li key={item.id}><Link to={`/anecdotes/${item.id}`}>{item.content}</Link></li>)}</ul>} />
      <Route path="/anecdotes/:id" element={<Anecdote items={items} />} />
      <Route path="/create" element={<Create add={add} />} />
      <Route path="/about" element={<p>A collection of anecdotes about software development.</p>} />
    </Routes></main></BrowserRouter>
}
