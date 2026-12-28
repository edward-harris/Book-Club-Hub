import { useState, useEffect } from 'react'
import './App.css'

function App() {
  const [books, setBooks] = useState([])
  const [error, setError] = useState('')

  useEffect(() => {
    const fetchBooks = async () => {
      try {
        const response = await fetch('/api/books/')

        if (!response.ok) {
          throw new Error('Failed to fetch books')
        }

        const data = await response.json()
        setBooks(data)
      } catch (err) {
        setError(err.message)
      }
    }

    fetchBooks()
  }, [])

  return (
    <main>
      <h1>Book Club Hub</h1>
      <h2>Books</h2>

      {error && <p>Error: {error}</p>}

      {books.length === 0 && !error && (
        <p>No books to display yet.</p>
      )}

      <ul>
        {books.map((book) => (
          <li key={book.id}>
            <strong>{book.title}</strong> by {book.author}
          </li>
        ))}
      </ul>
    </main>
  )
}

export default App