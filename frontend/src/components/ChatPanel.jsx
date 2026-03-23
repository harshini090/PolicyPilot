import React, { useState, useRef, useEffect } from 'react'
import MessageBubble from './MessageBubble'

const SAMPLE_QUESTIONS = [
  'Can I use BearcatGPT to analyze student feedback for research?',
  "Does UC's AI policy cover grant proposal writing?",
  'What counts as de-identified data under HIPAA?',
  'Can faculty use AI tools to grade student assignments?',
]

export default function ChatPanel({ messages, loading, error, onSubmit, isEmpty }) {
  const [input, setInput] = useState('')
  const messagesEndRef = useRef(null)

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' })
  }

  useEffect(() => {
    scrollToBottom()
  }, [messages])

  const handleSubmit = (e) => {
    e.preventDefault()
    if (input.trim() && !loading) {
      onSubmit(input)
      setInput('')
    }
  }

  const handleSampleQuestion = (question) => {
    onSubmit(question)
    setInput('')
  }

  return (
    <div className="flex flex-col w-full md:w-3/5 bg-white border-r border-gray-200">
      {/* Header */}
      <div className="border-b border-gray-200 px-6 py-4">
        <div className="flex items-center gap-2">
          <div className="w-10 h-10 bg-uc-red rounded-lg flex items-center justify-center">
            <span className="text-white font-bold text-lg">P</span>
          </div>
          <h1 className="text-2xl font-bold text-gray-900">PolicyPilot</h1>
        </div>
        <p className="text-sm text-gray-600 mt-1">UC Policy Assistant</p>
      </div>

      {/* Messages Container */}
      <div className="flex-1 overflow-y-auto px-6 py-4">
        {isEmpty ? (
          /* Empty State */
          <div className="flex flex-col items-center justify-center h-full">
            <div className="w-16 h-16 bg-uc-red/10 rounded-lg flex items-center justify-center mb-4">
              <svg className="w-8 h-8 text-uc-red" fill="currentColor" viewBox="0 0 20 20">
                <path d="M2 5a2 2 0 012-2h12a2 2 0 012 2v10a2 2 0 01-2 2H4a2 2 0 01-2-2V5z" />
              </svg>
            </div>
            <h2 className="text-xl font-semibold text-gray-900 mb-2">Ask me about UC policies</h2>
            <p className="text-gray-600 text-center mb-6 max-w-sm">
              I can help you understand AI usage policies, FERPA, HIPAA, and UC guidelines.
            </p>
            <div className="grid gap-2 w-full max-w-sm">
              {SAMPLE_QUESTIONS.map((q, i) => (
                <button
                  key={i}
                  onClick={() => handleSampleQuestion(q)}
                  className="text-left p-3 rounded-lg border border-gray-200 hover:border-uc-red hover:bg-red-50 transition-colors text-sm text-gray-700 hover:text-gray-900"
                >
                  {q}
                </button>
              ))}
            </div>
          </div>
        ) : (
          /* Messages */
          <div className="space-y-4">
            {messages.map((message, index) => (
              <MessageBubble key={index} message={message} />
            ))}
            {loading && (
              <div className="flex items-center gap-2 text-gray-600">
                <div className="flex gap-1">
                  <span className="w-2 h-2 bg-gray-400 rounded-full animate-bounce" style={{ animationDelay: '0ms' }} />
                  <span className="w-2 h-2 bg-gray-400 rounded-full animate-bounce" style={{ animationDelay: '150ms' }} />
                  <span className="w-2 h-2 bg-gray-400 rounded-full animate-bounce" style={{ animationDelay: '300ms' }} />
                </div>
                <span className="text-sm">PolicyPilot is searching policies...</span>
              </div>
            )}
            {error && (
              <div className="p-4 bg-red-50 border border-red-200 rounded-lg">
                <p className="text-sm text-red-800">{error}</p>
              </div>
            )}
            <div ref={messagesEndRef} />
          </div>
        )}
      </div>

      {/* Input Area */}
      <form onSubmit={handleSubmit} className="border-t border-gray-200 px-6 py-4 bg-gray-50">
        <div className="flex gap-2">
          <input
            type="text"
            value={input}
            onChange={(e) => setInput(e.target.value)}
            placeholder="Ask a question about UC policies..."
            className="flex-1 px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-uc-red focus:border-transparent"
            disabled={loading}
          />
          <button
            type="submit"
            disabled={loading || !input.trim()}
            className="px-4 py-2 bg-uc-red text-white rounded-lg hover:bg-red-700 disabled:bg-gray-400 transition-colors"
          >
            Send
          </button>
        </div>
      </form>
    </div>
  )
}
