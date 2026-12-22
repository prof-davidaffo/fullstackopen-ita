import React, { useEffect, useState } from 'react'
import axios from 'axios'

export default function App() {
  const [blogs, setBlogs] = useState([])
  const [error, setError] = useState(null)

  useEffect(() => {
    axios.get('/api/blogs')
      .then(response => setBlogs(response.data))
      .catch(() => setError('Impossibile caricare i blog. Controlla che il backend sia avviato.'))
  }, [])

  return (
    <div>
      <h2>blogs</h2>
      {error && <p role="alert">{error}</p>}
      {blogs.map(blog => <div key={blog.id}>{blog.title} {blog.author}</div>)}
    </div>
  )
}
