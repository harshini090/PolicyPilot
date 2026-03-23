"""
FastAPI application for PolicyPilot.
"""
import os
from typing import List, Dict, Any
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv
from agent import query_agent

# Load environment variables
load_dotenv()

app = FastAPI(title="PolicyPilot", version="1.0.0")

# Add CORS middleware - allow localhost:5173 (Vite dev server)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Request/Response models
class QueryRequest(BaseModel):
    question: str
    history: List[Dict[str, str]] = []


class Source(BaseModel):
    doc_name: str
    section: str
    snippet: str
    policy_area: str


class QueryResponse(BaseModel):
    answer: str
    sources: List[Source] = []
    steps: List[str] = []


@app.get("/health")
def health_check():
    """Health check endpoint."""
    return {"status": "ok", "service": "PolicyPilot"}


@app.post("/query")
def query(request: QueryRequest) -> QueryResponse:
    """
    Query the PolicyPilot agent.
    
    Args:
        request: QueryRequest with question and optional history
    
    Returns:
        QueryResponse with answer, sources, and reasoning steps
    """
    result = query_agent(request.question, request.history)
    
    # Format sources as Source objects
    sources = [Source(**src) for src in result.get("sources", [])]
    
    return QueryResponse(
        answer=result.get("answer", ""),
        sources=sources,
        steps=result.get("steps", [])
    )


if __name__ == "__main__":
    import uvicorn
    
    # Get port from environment or default to 8000
    port = int(os.getenv("PORT", 8000))
    
    print("Starting PolicyPilot backend...")
    print(f"Available at http://localhost:{port}")
    print("Run the frontend on http://localhost:5173")
    
    uvicorn.run(app, host="0.0.0.0", port=port)
