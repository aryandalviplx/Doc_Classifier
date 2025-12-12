import os
from functools import lru_cache

from dotenv import load_dotenv
from pydantic import Field
try:
    from pydantic_settings import BaseSettings
except ImportError:  # fallback for pydantic v1 environments
    from pydantic import BaseSettings

# Load env values (override to mirror config1.py behavior)
load_dotenv(override=True)

# Optional cloud logging flag 
CLOUD_LOGGING_DISABLED = os.getenv("CLOUD_LOGGING_DISABLED", "false").lower() == "true"


class Settings(BaseSettings):
    gcp_project_id: str | None = Field(default=None, env="GCP_PROJECT_ID")
    gcs_bucket: str = Field(default="doc-classifier-bucket", env="GCS_BUCKET")
    gcs_base_folder: str = Field(default="claims_document", env="GCS_BASE_FOLDER")
    model_name: str = Field(default="gemini-1.5-flash", env="MODEL_NAME")
    app_env: str = Field(default="local", env="APP_ENV")

    class Config:
        case_sensitive = False
        env_file = os.getenv("ENV_FILE", ".env")


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()

