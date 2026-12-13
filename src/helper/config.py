from functools import lru_cache

from pydantic import field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    # ---------- App ----------
    APP_NAME: str 
    APP_DESCRIPTION: str 
    APP_VERSION: str

    # ---------- Stage 1: Database + Firebase (مطلوبين) ----------
    DATABASE_URL: str
    FIREBASE_CREDENTIALS_PATH: str

    # ---------- Stage 2: LLM ----------
    GEMINI_API_KEY: str
    PRIMARY_LLM_MODEL: str
    GROQ_API_KEY: str 
    FALLBACK_LLM_1: str 
    FALLBACK_LLM_2: str

    # ---------- Stage 3: MQTT / EMQX ----------
    EMQX_BROKER_HOST: str
    EMQX_BROKER_PORT: int
    EMQX_USERNAME: str 
    EMQX_PASSWORD: str

    # ---------- Stage 4: Voice ----------
    GROQ_STT_MODEL: str
    TTS_PRIMARY: str 
    EDGE_TTS_VOICE_AR: str 
    TTS_FALLBACK_1: str
    AZURE_SPEECH_KEY: str 
    AZURE_SPEECH_REGION: str

    # ---------- Stage 5: Tools + Device ----------
    TAVILY_API_KEY: str 
    DEVICE_SECRET_SALT: str 
    JWT_SECRET_KEY: str 

    # ---------- Stage 6: Deployment ----------
    CLOUDFLARE_TUNNEL_TOKEN: str 

    @field_validator("DATABASE_URL")
    @classmethod
    def check_async_driver(cls, v: str) -> str:
        if not v.startswith("postgresql+asyncpg://"):
            raise ValueError("DATABASE_URL must start with postgresql+asyncpg://")
        return v


@lru_cache
def get_settings() -> Settings:
    return Settings()