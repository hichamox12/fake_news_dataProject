from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    # --- App ---
    APP_NAME: str = "FakeNews & Deepfake Detector"
    ENV: str = "dev"
    LOG_LEVEL: str = "info"
    API_V1_PREFIX: str = "/api/v1"

    # --- MongoDB ---
    MONGODB_URI: str = "mongodb://localhost:27017"
    MONGODB_DB: str = "fakenews"

    # --- News APIs ---
    NEWSAPI_KEY: str | None = None
    GDELT_BASE_URL: str = "https://api.gdeltproject.org/api/v2/doc/doc"
    GOOGLE_FACTCHECK_API_KEY: str | None = None

    # --- NVIDIA NIM ---
    # IMPORTANT: base URL WITHOUT /v1 (we add /v1 in endpoints)
    NVIDIA_NIM_BASE_URL: str = "https://integrate.api.nvidia.com"

    NVIDIA_TEXT_MODEL: str = "nvidia/nemotron-3-nano-30b-a3b"
    NVIDIA_TEXT_API_KEY: str | None = None

    NVIDIA_VISION_MODEL: str | None = None
    NVIDIA_VISION_API_KEY: str | None = None

    # --- Optional deepfake service (recommended for real video/image deepfake) ---
    DEEPFAKE_MODEL_BASE_URL: str | None = None


settings = Settings()
