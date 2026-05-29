"""
Sonic Curator Backend - Main FastAPI Application
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from config import settings
import uvicorn
from src.database.db_manager import init_db, engine
from src.database.models import Track
from src.api.routes import library

# Create FastAPI application
app = FastAPI(
    title="Sonic Curator API",
    description="Smart playlist manager for YouTube Music with genre tagging",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)
app.include_router(library.router)  # Include library routes

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def root():
    """Root endpoint - confirms API is running."""
    return {
        "message": "🎵 Sonic Curator API",
        "description": "Smart playlist manager for YouTube Music with genre tagging",
        "status": "running",
        "version": "1.0.0",
        "docs": "/docs"
    }


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    # Check database connection
    try:
        connection = engine.connect()
        connection.close()
        db_status = "connected"
    except Exception as e:
        db_status = f"error: {str(e)}"
    
    return {
        "status": "healthy",
        "database": db_status,
        "apis": {
            "spotify": "configured" if settings.spotify_client_id else "not_configured",
            "groq": "configured" if settings.groq_api_key else "not_configured",
            "genius": "configured" if settings.genius_access_token else "not_configured"
        }
    }



@app.on_event("startup")
async def startup_event():
    """Runs when the server starts."""
    print("🎵 Sonic Curator API starting up...")
    print(f"📊 Database: {settings.database_url}")
    print(f"🔧 Debug mode: {settings.debug}")
    print(f"🌎 Server: http://{settings.host}:{settings.port}")
    
    # Initialize database
    print("🗄️  Initializing database...")
    init_db()



if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host=settings.host,
        port=settings.port,
        reload=settings.debug
    )
