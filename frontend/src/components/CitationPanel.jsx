import React from 'react'

const POLICY_COLORS = {
  FERPA: 'bg-blue-100 text-blue-800 border-blue-300',
  HIPAA: 'bg-green-100 text-green-800 border-green-300',
  'UC-internal': 'bg-red-100 text-red-800 border-red-300',
  'federal-research': 'bg-amber-100 text-amber-800 border-amber-300',
  general: 'bg-gray-100 text-gray-800 border-gray-300',
}

export default function CitationPanel({ sources = [], isEmpty }) {
  return (
    <div className="hidden md:flex flex-col w-2/5 bg-gray-50 border-l border-gray-200">
      {/* Header */}
      <div className="border-b border-gray-200 px-6 py-4">
        <div className="flex items-center justify-between">
          <h2 className="text-lg font-semibold text-gray-900">Sources</h2>
          {!isEmpty && sources.length > 0 && (
            <span className="inline-flex items-center justify-center px-2 py-1 text-xs font-bold leading-none text-white bg-uc-red rounded-full">
              {sources.length}
            </span>
          )}
        </div>
      </div>

      {/* Sources Container */}
      <div className="flex-1 overflow-y-auto px-6 py-4">
        {isEmpty || sources.length === 0 ? (
          <div className="flex items-center justify-center h-full">
            <div className="text-center">
              <svg
                className="w-8 h-8 text-gray-400 mx-auto mb-3"
                fill="none"
                stroke="currentColor"
                viewBox="0 0 24 24"
              >
                <path
                  strokeLinecap="round"
                  strokeLinejoin="round"
                  strokeWidth={2}
                  d="M13 16h-1v-4h-1m1-4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z"
                />
              </svg>
              <p className="text-sm text-gray-600">Ask a question to see sources</p>
            </div>
          </div>
        ) : (
          <div className="space-y-3">
            {sources.map((source, index) => (
              <div
                key={index}
                className="p-4 bg-white rounded-lg border border-gray-200 hover:border-gray-300 hover:shadow-sm transition-all"
              >
                {/* Document Name */}
                <div className="mb-2">
                  <p className="font-semibold text-sm text-gray-900">{source.doc_name}</p>
                </div>

                {/* Policy Area Badge */}
                <div className="mb-2">
                  <span
                    className={`inline-block text-xs font-medium px-2 py-1 rounded border ${
                      POLICY_COLORS[source.policy_area] || POLICY_COLORS.general
                    }`}
                  >
                    {source.policy_area}
                  </span>
                </div>

                {/* Section */}
                {source.section && source.section !== 'General' && (
                  <p className="text-xs text-gray-600 mb-2">
                    <span className="font-medium">Section:</span> {source.section}
                  </p>
                )}

                {/* Snippet */}
                <p className="text-xs text-gray-700 leading-relaxed line-clamp-3">
                  "{source.snippet}"
                </p>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  )
}
