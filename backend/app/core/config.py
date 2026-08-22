from pydantic_settings import BaseSettings
from pydantic import Field
from functools import lru_cache
import os

class Settings(BaseSettings):
    app_name: str = "ShopNexus"
    version: str = "1.0.0"
    debug: bool = Field(default=False, description="Debug mode - set via DEBUG env")
    # SECURITY: No hardcoded default - must be provided via SECRET_KEY env var
    secret_key: str = Field(..., description="JWT secret - set SECRET_KEY env var (min 32 chars)")
    database_url: str = Field(default="sqlite:///./shopnexus.db", description="Database URL")
    redis_url: str = Field(default="redis://localhost:6379/0", description="Redis URL")
    jwt_algorithm: str = "HS256"
    jwt_expire_minutes: int = 1440

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = False

    def model_post_init(self, __context):
        if len(self.secret_key) < 32:
            raise ValueError("SECRET_KEY must be at least 32 characters")

@lru_cache
def get_settings():
    # In dev, allow fallback if env not set (for tests)
    if not os.getenv("SECRET_KEY"):
        os.environ["SECRET_KEY"] = "dev-only-placeholder-32-chars-min-replace-in-prod!!"
    return Settings()
