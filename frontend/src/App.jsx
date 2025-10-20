import React, { useState } from 'react'

const API_BASE = 'http://localhost:8000'

export default function App() {
  const [name, setName] = useState('')
  const [skillsText, setSkillsText] = useState('')
  const [userId, setUserId] = useState(null)
  const [recommendations, setRecommendations] = useState([])
  const [message, setMessage] = useState('')

  async function createUser() {
    const skills = skillsText.split(',').map(s => s.trim()).filter(Boolean)
    const res = await fetch(`${API_BASE}/users`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ name, skills })
    })
    const data = await res.json()
    if (res.ok) {
      setUserId(data.id)
      setMessage(`Created user id=${data.id}`)
    } else {
      setMessage(data.detail || 'Error creating user')
    }
  }

  async function seed() {
    const res = await fetch(`${API_BASE}/seed`)
    const data = await res.json()
    if (res.ok) setMessage(`Seeded ${data.seeded.length} internships`)
    else setMessage('Seed failed')
  }

  async function getRecommendations() {
    if (!userId) { setMessage('Create a user first'); return }
    const res = await fetch(`${API_BASE}/recommendations/${userId}`)
    const data = await res.json()
    if (res.ok) setRecommendations(data.recommendations)
    else setMessage(data.detail || 'Error fetching recommendations')
  }

  return (
    <div style={{ padding: 20, fontFamily: 'Arial, sans-serif' }}>
      <h1>InternFinder</h1>
      <div style={{ marginBottom: 12 }}>
        <h3>Create user</h3>
        <input placeholder="Name" value={name} onChange={e=>setName(e.target.value)} />
        <br />
        <input placeholder="Skills (comma separated) e.g. python, sql" value={skillsText} onChange={e=>setSkillsText(e.target.value)} style={{ width: 400 }} />
        <br />
        <button onClick={createUser}>Create User</button>
        <button onClick={seed} style={{ marginLeft: 8 }}>Seed sample internships</button>
        <button onClick={getRecommendations} style={{ marginLeft: 8 }}>Get Recommendations</button>
      </div>

      <div>
        <strong>Message:</strong> {message}
      </div>

      <div style={{ marginTop: 20 }}>
        <h3>Recommendations</h3>
        {recommendations.length === 0 && <div>No recommendations yet</div>}
        <ul>
          {recommendations.map(r => (
            <li key={r.id} style={{ marginBottom: 8 }}>
              <strong>{r.title}</strong> — score: {r.score.toFixed(3)}
              <div style={{ fontSize: 13 }}>{r.description}</div>
              <div style={{ fontSize: 12, color: '#666' }}>tags: {r.tags.join(', ')}</div>
            </li>
          ))}
        </ul>
      </div>
    </div>
  )
}
