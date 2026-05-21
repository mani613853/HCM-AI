@echo off
REM Setup script for AI-First CRM HCP Module (Windows)

echo.
echo 🚀 Setting up AI-First CRM HCP Module...
echo.

REM Check dependencies
echo ✓ Checking dependencies...
where docker >nul 2>nul
if errorlevel 1 (
    echo Docker is required. Please install Docker Desktop for Windows.
    pause
    exit /b 1
)

REM Setup backend
echo ✓ Setting up backend...
cd backend
if not exist .env (
    copy .env.example .env
    echo   → Created backend\.env (please add your Groq API key)
)
cd ..

REM Setup frontend
echo ✓ Setting up frontend...
cd frontend
if not exist .env (
    copy .env.example .env
    echo   → Created frontend\.env
)
cd ..

REM Start services
echo ✓ Starting Docker services...
docker-compose up -d

echo.
echo ✅ Setup complete!
echo.
echo 📋 Next steps:
echo   1. Add your Groq API key to backend\.env
echo   2. Wait for services to be healthy:
echo      - Backend: http://localhost:8000
echo      - Frontend: http://localhost:5173
echo      - PostgreSQL: localhost:5432
echo.
echo 🌐 Access the application:
echo   Frontend: http://localhost:5173
echo   API Docs: http://localhost:8000/docs
echo.
echo 📚 Documentation:
echo   README: See README.md
echo   Demo: See demo-script.md
echo   Samples: See SAMPLE_PROMPTS.md
echo.
echo 🛑 To stop services: docker-compose down
echo.
pause
