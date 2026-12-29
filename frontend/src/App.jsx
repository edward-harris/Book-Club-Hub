import { useState, useEffect } from 'react'
import './App.css'

function App() {
  const [books, setBooks] = useState([])
  const [members, setMembers] = useState([])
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

    const fetchMembers = async () => {
      try {
        const response = await fetch('/api/members/')

        if (!response.ok) {
          throw new Error('Failed to fetch members')
        }

        const data = await response.json()
        setMembers(data)
      } catch (err) {
        setError(err.message)
      }
    }
    fetchBooks()
    fetchMembers()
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
            <h2>Members</h2>

      {members.length === 0 ? (
        <p>No members to display yet.</p>
      ) : (
        <ul>
          {members.map((member) => (
            <li key={member.id}>
              <strong>{member.name}</strong>
            </li>
          ))}
        </ul>
      )}
    </main>
  )
}

export default App