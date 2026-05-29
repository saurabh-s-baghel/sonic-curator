"""
Configuration management for Sonic Curator backend.
Loads settings from environment variables.
"""
from pydantic_settings import BaseSettings
from typing import List


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""
    
    # Database
    database_url: str = "sqlite:///./data/sonic_curator.db"
    
    # Security
    secret_key: str
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 60 * 24 * 90  # 90 days
    
    # External APIs
    spotify_client_id: str = ""
    spotify_client_secret: str = ""
    groq_api_key: str = ""
    genius_access_token: str = ""
    
    # CORS
    cors_origins: str = "http://localhost:8081"
    
    # Server
    host: str = "0.0.0.0"
    port: int = 8000
    debug: bool = True
    
    class Config:
        env_file = ".env"
        case_sensitive = False
    
    @property
    def cors_origins_list(self) -> List[str]:
        """Convert comma-separated CORS origins to list."""
        return [origin.strip() for origin in self.cors_origins.split(",")]


# Global settings instance
settings = Settings()
