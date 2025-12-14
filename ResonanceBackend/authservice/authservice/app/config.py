from pydantic_settings import BaseSettings
from pydantic import Field
from typing import List


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""
    
    # Application
    app_name: str = Field(default="Resonance Auth Service")
    app_version: str = Field(default="1.0.0")
    debug: bool = Field(default=False)
    environment: str = Field(default="production")
    
    # Server
    host: str = Field(default="0.0.0.0")
    port: int = Field(default=8001)
    
    # Supabase
    supabase_url: str = Field(..., description="Supabase project URL")
    supabase_key: str = Field(..., description="Supabase anon key")
    supabase_service_key: str = Field(..., description="Supabase service role key")
    
    # Database
    database_url: str = Field(..., description="PostgreSQL connection string")
    
    # JWT
    secret_key: str = Field(..., description="Secret key for JWT encoding")
    algorithm: str = Field(default="HS256")
    access_token_expire_minutes: int = Field(default=30)
    refresh_token_expire_days: int = Field(default=7)
    
    # CORS
    allowed_origins: str = Field(default="http://localhost:4200")
    
    # API Gateway
    api_gateway_url: str = Field(default="http://localhost:8080")
    
    # Eureka
    eureka_server_url: str = Field(default="http://localhost:8761/eureka")
    service_name: str = Field(default="auth-service")
    
    class Config:
        env_file = ".env"
        case_sensitive = False
    
    def get_allowed_origins(self) -> List[str]:
        """Parse comma-separated origins into a list."""
        return [origin.strip() for origin in self.allowed_origins.split(",")]


# Global settings instance
settings = Settings()
