import { useState, useEffect } from 'react'
import './App.css'

function App() {
  const [books, setBooks] = useState([])
  const [members, setMembers] = useState([])
  const [clubs, setClubs] = useState([])
  const [meetings, setMeetings] = useState([])
  const [reviews, setReviews] = useState([])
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
    const fetchClubs = async () => {
  try {
    const response = await fetch('/api/clubs/')

    if (!response.ok) {
      throw new Error('Failed to fetch clubs')
    }

    const data = await response.json()
    setClubs(data)
  } catch (err) {
    setError(err.message)
  }
}
    const fetchMeetings = async () => {
      try {
        const response = await fetch('/api/meetings/')

        if (!response.ok) {
          throw new Error('Failed to fetch meetings')
        }

        const data = await response.json()
        setMeetings(data)
      } catch (err) {
        setError(err.message)
      }
    }
        const fetchReviews = async () => {
      try {
        const response = await fetch('/api/reviews/')

        if (!response.ok) {
          throw new Error('Failed to fetch reviews')
        }

        const data = await response.json()
        setReviews(data)
      } catch (err) {
        setError(err.message)
      }
    }
    fetchBooks()
    fetchMembers()
    fetchClubs()
    fetchMeetings()
    fetchReviews()
  }, [])
  
  return (
    <main>
      <h1>Book Club Hub</h1>
      <nav className="dashboard-nav" aria-label="Book Club Hub sections">
  <a href="#books">Books</a>
  <a href="#members">Members</a>
  <a href="#clubs">Clubs</a>
  <a href="#meetings">Meetings</a>
  <a href="#reviews">Reviews</a>
</nav>
      <div className="dashboard-grid">
        <section id="books" className="card">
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
        </section>

        <section id="members" className="card">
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
        </section>

        <section id="clubs" className="card">
          <h2>Clubs</h2>

          {clubs.length === 0 ? (
            <p>No clubs to display yet.</p>
          ) : (
            <ul>
              {clubs.map((club) => (
                <li key={club.id}>
                  <strong>{club.name}</strong>
                </li>
              ))}
            </ul>
          )}
        </section>

        <section id="meetings" className="card">
          <h2>Meetings</h2>

          {meetings.length === 0 ? (
            <p>No meetings to display yet.</p>
          ) : (
            <ul>
              {meetings.map((meeting) => (
                <li key={meeting.id}>
                  <strong>Meeting #{meeting.id}</strong>
                  <br />
                  Date: {new Date(meeting.meeting_date).toLocaleDateString('en-US', {
                    year: 'numeric',
                    month: 'long',
                    day: 'numeric',
                    timeZone: 'UTC'
                  })}
                  <br />
                  Location: {meeting.location}
                </li>
              ))}
            </ul>
          )}
        </section>

        <section id="reviews" className="card">
          <h2>Reviews</h2>

          {reviews.length === 0 ? (
            <p>No reviews to display yet.</p>
          ) : (
            <ul>
              {reviews.map((review) => (
                <li key={review.id}>
                  <strong>Review #{review.id}</strong>
                  <br />
                  Rating: {review.rating}/5
                  <br />
                  Comment: {review.comment || 'No comment provided'}
                </li>
              ))}
            </ul>
          )}
        </section>
      </div>
    </main>
  )
}

export default App