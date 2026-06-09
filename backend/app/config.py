"""
Application Configuration Management
"""

import os
from typing import Optional
from pydantic_settings import BaseSettings
from pydantic import Field


class Settings(BaseSettings):
    """
    Application settings loaded from environment variables
    """
    
    # =====================================================================
    # APPLICATION SETTINGS
    # =====================================================================
    APP_NAME: str = Field(default="Network Security Platform", env="APP_NAME")
    APP_VERSION: str = Field(default="0.1.0", env="APP_VERSION")
    DEBUG: bool = Field(default=True, env="DEBUG")
    ENVIRONMENT: str = Field(default="development", env="ENVIRONMENT")
    
    # =====================================================================
    # DATABASE SETTINGS
    # =====================================================================
    DATABASE_URL: str = Field(
        default="sqlite:///./network_platform.db",
        env="DATABASE_URL"
    )
    # For PostgreSQL use: postgresql://user:password@localhost/dbname
    
    # =====================================================================
    # JWT SETTINGS
    # =====================================================================
    SECRET_KEY: str = Field(
        default="your-secret-key-change-in-production",
        env="SECRET_KEY"
    )
    ALGORITHM: str = Field(default="HS256", env="ALGORITHM")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = Field(default=30, env="ACCESS_TOKEN_EXPIRE_MINUTES")
    
    # =====================================================================
    # AI/LLM SETTINGS
    # =====================================================================
    OPENAI_API_KEY: Optional[str] = Field(default=None, env="OPENAI_API_KEY")
    OPENAI_MODEL: str = Field(default="gpt-3.5-turbo", env="OPENAI_MODEL")
    USE_LOCAL_LLM: bool = Field(default=False, env="USE_LOCAL_LLM")
    LOCAL_LLM_URL: Optional[str] = Field(default=None, env="LOCAL_LLM_URL")
    
    # =====================================================================
    # CORS SETTINGS
    # =====================================================================
    ALLOWED_ORIGINS: list = [
        "http://localhost:3000",
        "http://localhost:5173",
        "http://127.0.0.1:3000",
        "http://127.0.0.1:5173"
    ]
    
    # =====================================================================
    # RATE LIMITING
    # =====================================================================
    RATE_LIMIT_ENABLED: bool = Field(default=True, env="RATE_LIMIT_ENABLED")
    RATE_LIMIT_REQUESTS: int = Field(default=100, env="RATE_LIMIT_REQUESTS")
    RATE_LIMIT_PERIOD: int = Field(default=60, env="RATE_LIMIT_PERIOD")  # seconds
    
    # =====================================================================
    # LOGGING
    # =====================================================================
    LOG_LEVEL: str = Field(default="INFO", env="LOG_LEVEL")
    
    class Config:
        env_file = ".env"
        case_sensitive = True


# Singleton instance
settings = Settings()
