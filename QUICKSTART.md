# QUICKSTART Guide - PolicyPilot

This guide will get PolicyPilot running in < 10 minutes.

## Prerequisites

- Python 3.10+ 
- Node.js 16+
- OpenAI API key (get one at https://platform.openai.com/api-keys)

## Backend Setup (5 minutes)

### 1. Install Dependencies

```bash
cd policypilot/backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Configure Environment

```bash
cp .env.example .env
# Edit .env and replace 'your_api_key_here' with your actual OpenAI API key
```

Example `.env`:
```
OPENAI_API_KEY=sk-...your-key-here
OPENAI_MODEL=gpt-4o
EMBED_MODEL=text-embedding-3-small
```

Optional - For Azure OpenAI:
```
OPENAI_BASE_URL=https://your-instance.openai.azure.com/
OPENAI_API_KEY=your-azure-key
```

### 3. Load Sample Documents (optional but recommended)

```bash
python ingest.py
```

This will:
- Create 3 sample policy documents in `./docs/`
- Load them into ChromaDB at `./chroma_db/`
- Takes ~30-60 seconds on first run

**Note:** If you get OpenAI key errors and want to test the UI without a real key, see Testing Below.

### 4. Start Backend Server

```bash
python main.py
```

You should see:
```
Starting PolicyPilot backend...
Available at http://localhost:8000
```

The API is ready when you see this. Test health: http://localhost:8000/health

## Frontend Setup (3 minutes)

### In a new terminal:

```bash
cd policypilot/frontend
npm install
npm run dev
```

Browser opens automatically at `http://localhost:5173`

## That's It!

You should now see:
- PolicyPilot chat interface on the left
- Sample suggestion chips (empty state)
- Ready to ask questions

**Try this first question:**
> "Can I use BearcatGPT to analyze de-identified student survey data?"

You should see:
- An answer with citations
- Sources panel on the right showing which documents were used
- Reasoning steps (click "How I found this")

## Testing Without a Real API Key

If you want to test the UI structure without calling OpenAI:

```bash
cd backend
python ingest_mock.py
```

This creates sample documents but doesn't require a valid API key. The backend will fail on queries (since it needs a real key to call OpenAI), but you can at least see the chatUI.

## Common Issues

### Issue: "OPENAI_API_KEY not set"
**Fix:** Make sure `.env` file exists in `backend/` with your key

### Issue: "ChromaDB empty"
**Fix:** Run `python ingest.py` in the backend directory

### Issue: CORS error
**Fix:** Make sure:
- Backend is on `http://localhost:8000`
- Frontend is on `http://localhost:5173`
- Both are running

### Issue: "Cannot find module 'react'"
**Fix:** Run `npm install` in `frontend/` directory

## Adding Real Policy Documents

1. Place PDFs or TXT files in `backend/docs/`
2. Name them to help categorization:
   - `UC_*.txt` → UC policies
   - `FERPA*.txt` → FERPA
   - `HIPAA*.txt` → HIPAA
   - `NIH*.txt` or `NSF*.txt` → Federal research
3. Run `python ingest.py` again
4. Documents will be automatically chunked and loaded

## Next Steps

- Review [README.md](README.md) for full architecture details
- Deploy to Azure (see README deployment section)
- Add more policy documents
- Connect to n8n for workflow automation

## Support

For issues:
1. Check that both backend and frontend are running
2. Check browser console (F12) for frontend errors
3. Check backend terminal for error messages
4. Verify your OpenAI API key is valid (test at https://platform.openai.com/api-keys)
