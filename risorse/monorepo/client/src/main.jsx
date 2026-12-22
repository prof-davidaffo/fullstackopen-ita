import React, { useEffect, useState } from 'react'
import { createRoot } from 'react-dom/client'

function App() {
  const [message, setMessage] = useState('Loading...')
  useEffect(() => { fetch('/api/ping').then(response => response.json()).then(data => setMessage(data.message)).catch(() => setMessage('Server unavailable')) }, [])
  return <main><h1>Client and server</h1><p>{message}</p></main>
}
createRoot(document.getElementById('root')).render(<App />)
