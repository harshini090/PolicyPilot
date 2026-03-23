#!/bin/bash
# Run on every Render startup: seed ChromaDB then start the server
set -e
echo "Running document ingestion..."
python ingest.py
echo "Starting FastAPI server..."
exec uvicorn main:app --host 0.0.0.0 --port "${PORT:-8000}"
