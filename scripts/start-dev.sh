#!/bin/bash

echo "Starting development servers..."

# Start databases with Docker
docker-compose up -d postgres mongodb redis

# Wait for databases to be ready
echo "Waiting for databases to start..."
sleep 5

# Start backend in background
echo "Starting backend..."
cd backend
source venv/bin/activate 2>/dev/null || python -m venv venv && source venv/bin/activate
pip install -r requirements.txt -q
uvicorn app.main:app --reload --port 8000 &
BACKEND_PID=$!
cd ..

# Start frontend
echo "Starting frontend..."
cd frontend
npm run dev &
FRONTEND_PID=$!
cd ..

echo ""
echo "=== Development servers started ==="
echo "Frontend: http://localhost:3000"
echo "Backend:  http://localhost:8000/docs"
echo ""
echo "Press Ctrl+C to stop all servers"

# Wait for Ctrl+C
trap "kill $BACKEND_PID $FRONTEND_PID 2>/dev/null; docker-compose stop postgres mongodb redis; exit" INT
wait
