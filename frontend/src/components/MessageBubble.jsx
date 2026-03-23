import React, { useState } from 'react'
import ReactMarkdown from 'react-markdown'

export default function MessageBubble({ message }) {
  const [showSteps, setShowSteps] = useState(false)
  const isUser = message.role === 'user'

  return (
    <div className={`flex ${isUser ? 'justify-end' : 'justify-start'}`}>
      <div
        className={`max-w-xs md:max-w-2xl px-4 py-3 rounded-lg ${
          isUser
            ? 'bg-gray-200 text-gray-900'
            : 'bg-white text-gray-900 border border-gray-200 shadow-sm'
        }`}
      >
        {isUser ? (
          <p className="text-sm md:text-base leading-relaxed">{message.content}</p>
        ) : (
          <div className="prose prose-sm max-w-none text-gray-900
            prose-headings:text-gray-900 prose-headings:font-semibold
            prose-h2:text-base prose-h2:mt-3 prose-h2:mb-1
            prose-h3:text-sm prose-h3:mt-2 prose-h3:mb-1
            prose-p:my-1 prose-p:leading-relaxed
            prose-ul:my-1 prose-ul:pl-4
            prose-ol:my-1 prose-ol:pl-4
            prose-li:my-0.5
            prose-strong:text-gray-900
            prose-blockquote:border-l-2 prose-blockquote:border-gray-300
            prose-blockquote:pl-3 prose-blockquote:italic prose-blockquote:text-gray-700
            prose-blockquote:my-1
            prose-hr:my-2 prose-hr:border-gray-200
            prose-table:text-xs prose-th:bg-gray-50 prose-th:p-2 prose-td:p-2
            prose-code:text-xs prose-code:bg-gray-100 prose-code:px-1 prose-code:rounded">
            <ReactMarkdown>{message.content}</ReactMarkdown>
          </div>
        )}

        {/* Reasoning steps collapsible */}
        {!isUser && message.steps && message.steps.length > 0 && (
          <div className="mt-3 pt-3 border-t border-gray-200">
            <button
              onClick={() => setShowSteps(!showSteps)}
              className="text-xs text-gray-500 hover:text-gray-800 font-medium flex items-center gap-1"
            >
              <span>{showSteps ? '▼' : '▶'}</span>
              How I found this ({message.steps.length} {message.steps.length === 1 ? 'step' : 'steps'})
            </button>
            {showSteps && (
              <div className="mt-2 space-y-1">
                {message.steps.map((step, i) => (
                  <div key={i} className="text-xs text-gray-500 pl-4">
                    <span className="text-gray-400">→</span> {step}
                  </div>
                ))}
              </div>
            )}
          </div>
        )}
      </div>
    </div>
  )
}
