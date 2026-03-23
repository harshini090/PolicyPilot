#!/bin/bash
# Complete setup script for PolicyPilot

set -e

ROOT="$(dirname "$0")"
echo "================================"
echo "  PolicyPilot - Setup Script"
echo "================================"
echo ""
echo "Setting up PolicyPilot..."
echo ""

# Backend setup
echo "📦 Backend setup..."
cd "$ROOT/backend"

if [ ! -d "venv" ]; then
    echo "  • Creating virtual environment..."
    python3 -m venv venv
fi

source venv/bin/activate

echo "  • Installing dependencies..."
pip install -q -r requirements.txt

echo "  • Creating .env file..."
if [ ! -f ".env" ]; then
    cp .env.example .env
    echo "  ⚠️  IMPORTANT: Edit .env and add your OpenAI API key!"
    echo "    nano .env"
fi

echo "  • Creating sample policy documents..."
python3 ingest_mock.py > /dev/null 2>&1

echo "  ✓ Backend ready!"

# Frontend setup
echo ""
echo "📦 Frontend setup..."
cd "$ROOT/frontend"

if [ ! -d "node_modules" ]; then
    echo "  • Installing npm packages..."
    npm install -q
fi

echo "  ✓ Frontend ready!"

# Done
echo ""
echo "================================"
echo "  ✓ Setup Complete!"
echo "================================"
echo ""
echo "To start PolicyPilot:"
echo ""
echo "Terminal 1 - Backend:"
echo "  cd $ROOT/backend"
echo "  source venv/bin/activate"
echo "  python main.py"
echo ""
echo "Terminal 2 - Frontend:"
echo "  cd $ROOT/frontend"
echo "  npm run dev"
echo ""
echo "Then open: http://localhost:5173"
echo ""
