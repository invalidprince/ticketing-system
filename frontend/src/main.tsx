import React from 'react'
import { createRoot } from 'react-dom/client'

function App() {
  return (
    <div style={{fontFamily:'system-ui', padding: 24}}>
      <h1>Ticketing System (Frontend Placeholder)</h1>
      <p>Backend API should be running at <code>http://localhost:8000</code>.</p>
      <p>This is a minimal placeholder to keep Render happy; replace with full UI later.</p>
    </div>
  )
}

createRoot(document.getElementById('root')!).render(<App />)
