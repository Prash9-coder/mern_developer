#!/bin/bash

# ============================================
# MERN AI DEVELOPER - RUN SCRIPT
# ============================================

set -e

echo "🚀 Starting MERN AI Developer..."
echo ""

# Colors
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m'

# Check if setup was done
if [ ! -d "backend/venv" ]; then
    echo -e "${YELLOW}⚠️  Backend not set up. Running setup...${NC}"
    ./setup.sh
fi

if [ ! -d "frontend/node_modules" ]; then
    echo -e "${YELLOW}⚠️  Frontend not set up. Running setup...${NC}"
    ./setup.sh
fi

# Function to cleanup on exit
cleanup() {
    echo ""
    echo "🛑 Shutting down..."
    kill $(jobs -p) 2>/dev/null
    exit
}

trap cleanup SIGINT SIGTERM

# Start Backend
echo "🐍 Starting Backend API..."
cd backend
source venv/bin/activate || source venv/Scripts/activate
python main.py &
BACKEND_PID=$!
cd ..

# Wait for backend to start
sleep 3

# Start Frontend
echo "⚛️ Starting Frontend..."
cd frontend
npm run dev &
FRONTEND_PID=$!
cd ..

echo ""
echo "=========================================="
echo -e "${GREEN}✅ Application Started!${NC}"
echo "=========================================="
echo ""
echo "🌐 Frontend: http://127.0.0.1:3000"
echo "🔧 Backend API: http://127.0.0.1:5000"
echo "📚 API Docs: http://127.0.0.1:5000/docs"
echo ""
echo "Press Ctrl+C to stop all servers"
echo ""

# Wait for processes
wait