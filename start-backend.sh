#!/bin/bash
# Start PolicyPilot - Backend Server
# Run this in one terminal

cd "$(dirname "$0")/backend"
source venv/bin/activate

echo "================================"
echo "  PolicyPilot - Backend Server"
echo "================================"
echo ""
echo "Starting backend server..."
echo "API will be available at: http://localhost:8000"
echo "Health check: http://localhost:8000/health"
echo ""
echo "In a new terminal, run:"
echo "  cd policypilot/frontend && npm run dev"
echo ""
echo "================================"
echo ""

python main.py
