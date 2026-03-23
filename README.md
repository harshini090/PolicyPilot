# PolicyPilot - UC AI Policy Assistant

PolicyPilot is an intelligent policy assistant that helps UC faculty, staff, and students get accurate answers to questions about AI usage, FERPA, HIPAA, and institutional guidelines. It uses Retrieval-Augmented Generation (RAG) powered by a LangChain ReAct agent to answer complex, multi-hop policy questions with accurate citations.

## Features

- **Multi-hop reasoning**: Agent can search multiple policy documents to answer complex questions
- **Source citations**: Every answer includes specific document references and snippets
- **Reasoning transparency**: See the agent's intermediate steps for how it arrived at answers
- **Policy coverage**: FERPA, HIPAA, UC AI policies, federal research guidelines
- **Easy to extend**: Drop new PDFs into `backend/docs/` and re-run ingestion

## Tech Stack

- **Backend**: FastAPI (Python)
- **AI/Agent**: LangChain ReAct agent with OpenAI GPT-4o
- **Embeddings**: OpenAI text-embedding-3-small
- **Vector Store**: ChromaDB (local, persistent)
- **Frontend**: React + Vite + Tailwind CSS
- **Orchestration**: Easy to integrate with n8n or other platforms

## Setup

### Prerequisites

- Python 3.10+
- Node.js 16+
- OpenAI API key

### Backend Setup

1. **Navigate to backend directory**
   ```bash
   cd policypilot/backend
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment**
   ```bash
   cp .env.example .env
   # Edit .env and add your OpenAI API key
   ```

5. **Ingest sample policy documents**
   ```bash
   python ingest.py
   ```
   This creates sample policy documents in `./docs/` and loads them into ChromaDB.

6. **Start the backend**
   ```bash
   python main.py
   ```
   Server runs at `http://localhost:8000`

### Frontend Setup

1. **Navigate to frontend directory**
   ```bash
   cd policypilot/frontend
   ```

2. **Install dependencies**
   ```bash
   npm install
   ```

3. **Start development server**
   ```bash
   npm run dev
   ```
   Opens at `http://localhost:5173`

## Usage

### Adding Real Policy Documents

1. Place PDF or TXT files in `backend/docs/`
2. Name them to help with classification:
   - `UC_*.txt` → UC internal policies
   - `FERPA*.txt` → FERPA-related documents
   - `HIPAA*.txt` → HIPAA-related documents
   - `NIH*.txt` or `NSF*.txt` → Federal research policies
   - Others → General category

3. Re-run ingestion:
   ```bash
   cd backend
   python ingest.py
   ```

### Example Questions

- "Can I use BearcatGPT to analyze de-identified student survey data?"
- "Does UC's AI policy allow me to submit a grant proposal written with AI assistance?"
- "What counts as de-identified data under HIPAA?"
- "Can I store patient data in an AI tool for research purposes?"

## Architecture

### RAG + ReAct Agent Pattern

```
User Question
    ↓
LangChain ReAct Agent (reasoning loop)
    ↓
    ├→ Tool: search_policy_docs(query)
    │   Returns: Top 4 chunks from ChromaDB with metadata
    │
    └→ Tool: get_policy_summary(policy_area)
        Returns: Brief summary of FERPA/HIPAA/etc.
    ↓
    Combines retrieved context + reasoning
    ↓
Answer + Source Citations
```

### Components

- **main.py**: FastAPI app with `/query` endpoint and health check
- **agent.py**: LangChain ReAct agent with two tools and system prompt
- **retriever.py**: ChromaDB wrapper with OpenAI embeddings
- **ingest.py**: Loads PDFs/TXTs, chunks at 600 tokens, stores with metadata
- **Frontend**: React chat UI with two-panel layout (messages + citations)

## Deployment & Azure OpenAI

### Using Azure OpenAI

1. Update `.env`:
   ```
   OPENAI_BASE_URL=https://your-instance.openai.azure.com/
   OPENAI_API_KEY=your_azure_key
   OPENAI_MODEL=deployment-name
   ```

2. No code changes needed—it's already configured via environment variables!

### Production Deployment

- Backend: Deploy FastAPI app to Azure App Service, Container Apps, or AKS
- Frontend: Deploy to Static Web Apps or CDN
- Vector store: ChromaDB persists to disk (mount persistent volume in containers)
- Integrate with n8n for orchestrated workflows

## API Reference

### POST /query
Query the PolicyPilot agent.

**Request:**
```json
{
  "question": "Can I use BearcatGPT for student research?",
  "history": []
}
```

**Response:**
```json
{
  "answer": "According to UC AI Acceptable Use Policy (Section: Section X): ...",
  "sources": [
    {
      "doc_name": "UC_AI_Acceptable_Use_Policy.txt",
      "section": "PERMITTED USES",
      "snippet": "Using BearcatGPT to brainstorm ideas, outline research papers...",
      "policy_area": "UC-internal"
    }
  ],
  "steps": [
    "search_policy_docs: UC policy on student AI usage",
    "search_policy_docs: FERPA compliance for student data"
  ]
}
```

### GET /health
Health check endpoint.

**Response:**
```json
{
  "status": "ok",
  "service": "PolicyPilot"
}
```

## Development

### Backend Structure
```
backend/
├── main.py              # FastAPI app
├── agent.py             # ReAct agent logic
├── retriever.py         # ChromaDB client
├── ingest.py            # Document ingestion
├── docs/                # Policy documents (PDFs/TXTs)
├── chroma_db/           # Persistent vector store
├── requirements.txt
└── .env
```

### Frontend Structure
```
frontend/
├── src/
│   ├── App.jsx
│   ├── main.jsx
│   ├── index.css
│   └── components/
│       ├── ChatPanel.jsx      # Message history + input
│       ├── CitationPanel.jsx  # Sources display
│       └── MessageBubble.jsx  # Message UI
├── index.html
├── vite.config.js
├── tailwind.config.js
└── package.json
```

## Troubleshooting

### "No policy documents loaded"
- Run `python ingest.py` in the backend directory
- Check that documents exist in `backend/docs/`

### CORS errors
- Ensure backend is running on `http://localhost:8000`
- Frontend dev server is on `http://localhost:5173`
- CORS is already configured in `main.py`

### OpenAI API key issues
- Check `.env` file has `OPENAI_API_KEY` set
- Verify key has access to gpt-4o and text-embedding-3-small models
- For Azure OpenAI, set `OPENAI_BASE_URL` and use deployment names

## Future Enhancements

- Multi-user support with session management
- Admin interface to manage documents
- Feedback mechanism to improve retrieval
- Integration with n8n for no-code orchestration
- Role-based access control (RBAC) for different UC departments
- Advanced analytics on policy questions

## License

University of Cincinnati - Internal Use Only

## Support

For questions or issues, contact the Office of Information Technology or submit an issue to the dev team.
