import React, { useState, useRef, useEffect } from 'react'
import ChatPanel from './components/ChatPanel'
import CitationPanel from './components/CitationPanel'

export default function App() {
  const [messages, setMessages] = useState([])
  const [sources, setSources] = useState([])
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)

  const API_BASE = import.meta.env.VITE_API_BASE || 'http://localhost:8000'

  const handleSubmit = async (question) => {
    setError(null)
    setLoading(true)

    // Add user message
    const userMessage = { role: 'user', content: question }
    const newMessages = [...messages, userMessage]
    setMessages(newMessages)

    try {
      const response = await fetch(`${API_BASE}/query`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          question,
          history: newMessages.filter(m => m.role === 'assistant').map(m => ({ role: 'assistant', content: m.content })),
        }),
      })

      if (!response.ok) {
        throw new Error('Failed to get response from server')
      }

      const data = await response.json()

      // Add assistant message with metadata
      const assistantMessage = {
        role: 'assistant',
        content: data.answer,
        sources: data.sources,
        steps: data.steps,
      }

      setMessages([...newMessages, assistantMessage])
      setSources(data.sources)
    } catch (err) {
      console.error('Error:', err)
      setError(err.message || 'An error occurred. Please try again.')
      const errorMessage = {
        role: 'assistant',
        content: `Error: ${err.message}`,
      }
      setMessages([...newMessages, errorMessage])
    } finally {
      setLoading(false)
    }
  }

  const showEmpty = messages.length === 0

  return (
    <div className="flex h-screen bg-gray-50">
      <ChatPanel
        messages={messages}
        loading={loading}
        error={error}
        onSubmit={handleSubmit}
        isEmpty={showEmpty}
      />
      <CitationPanel sources={sources} isEmpty={showEmpty} />
    </div>
  )
}
