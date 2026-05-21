#!/bin/bash

# Setup script for AI-First CRM HCP Module

set -e

echo "🚀 Setting up AI-First CRM HCP Module..."

# Check dependencies
echo "✓ Checking dependencies..."
command -v docker >/dev/null 2>&1 || { echo "Docker is required. Please install Docker."; exit 1; }
command -v docker-compose >/dev/null 2>&1 || { echo "Docker Compose is required. Please install Docker Compose."; exit 1; }

# Setup backend
echo "✓ Setting up backend..."
cd backend
if [ ! -f .env ]; then
    cp .env.example .env
    echo "  → Created backend/.env (please add your Groq API key)"
fi
cd ..

# Setup frontend
echo "✓ Setting up frontend..."
cd frontend
if [ ! -f .env ]; then
    cp .env.example .env
    echo "  → Created frontend/.env"
fi
cd ..

# Start services
echo "✓ Starting Docker services..."
docker-compose up -d

echo ""
echo "✅ Setup complete!"
echo ""
echo "📋 Next steps:"
echo "  1. Add your Groq API key to backend/.env"
echo "  2. Wait for services to be healthy:"
echo "     - Backend: http://localhost:8000"
echo "     - Frontend: http://localhost:5173"
echo "     - PostgreSQL: localhost:5432"
echo ""
echo "🌐 Access the application:"
echo "  Frontend: http://localhost:5173"
echo "  API Docs: http://localhost:8000/docs"
echo ""
echo "📚 Documentation:"
echo "  README: See README.md"
echo "  Demo: See demo-script.md"
echo "  Samples: See SAMPLE_PROMPTS.md"
echo ""
echo "🛑 To stop services: docker-compose down"
