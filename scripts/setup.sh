#!/bin/bash

echo "=== Korea Travel Curator Setup ==="

# Check if .env exists
if [ ! -f .env ]; then
    echo "Creating .env from .env.example..."
    cp .env.example .env
    echo "Please edit .env and add your API keys"
fi

# Create logs directory
mkdir -p logs

# Frontend setup
echo "Setting up frontend..."
cd frontend
npm install
cd ..

# Backend setup
echo "Setting up backend..."
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cd ..

# Data pipeline setup
echo "Setting up data pipeline..."
cd data-pipeline
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cd ..

echo "=== Setup Complete ==="
echo "Run 'docker-compose up -d' to start all services"
