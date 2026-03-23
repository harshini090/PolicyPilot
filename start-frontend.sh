#!/bin/bash
# Start PolicyPilot - Frontend Server
# Run this in another terminal

cd "$(dirname "$0")/frontend"

echo "================================"
echo "  PolicyPilot - Frontend Server"
echo "================================"
echo ""
echo "Installing dependencies if needed..."
npm install > /dev/null 2>&1

echo "Starting dev server..."
echo "Frontend will be available at: http://localhost:5173"
echo ""
echo "Make sure backend is running on http://localhost:8000"
echo ""
echo "================================"
echo ""

npm run dev
