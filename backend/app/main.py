"""
AI-First CRM HCP Module - Main FastAPI Application
"""

from contextlib import asynccontextmanager
from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import Base, engine
from app.api.chat import router as chat_router

# Load environment variables from .env file
load_dotenv()

# Create tables on startup (graceful fallback if DB not available)
try:
    Base.metadata.create_all(bind=engine)
    print("Database initialized")
except Exception as e:
    print(f"Database connection unavailable: {str(e)}")
    print("  Running in degraded mode (Groq API tools only, no database persistence)")


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    print("Application startup complete")
    yield
    # Shutdown
    print("Application shutdown")


app = FastAPI(
    title="AI-First CRM HCP Module",
    description="Healthcare Professional CRM with AI Assistant",
    version="1.0.0",
    lifespan=lifespan,
)

# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],
    allow_origin_regex=(
        r"^http://("
        r"localhost|127\.0\.0\.1|"
        r"10\.\d+\.\d+\.\d+|"
        r"192\.168\.\d+\.\d+|"
        r"172\.(1[6-9]|2\d|3[01])\.\d+\.\d+"
        r"):\d+$"
    ),
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(chat_router, prefix="/api", tags=["chat"])


@app.get("/")
def read_root():
    """Health check endpoint"""
    return {"status": "ok", "message": "AI-First CRM HCP Module API"}


@app.get("/health")
def health_check():
    """Health check"""
    return {"status": "healthy"}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)
