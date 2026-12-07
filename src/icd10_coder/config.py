"""Central settings, loaded from environment variables / the .env file.

Every other module imports `settings` from here instead of reading os.environ
directly, so configuration lives in one place.
"""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    database_url: str = "postgresql://icd10:icd10@localhost:5433/icd10"
    embedding_model: str = "BAAI/bge-small-en-v1.5"

    llm_base_url: str = "https://generativelanguage.googleapis.com/v1beta/openai/"
    llm_api_key: str = ""
    llm_model: str = "gemini-3.5-flash"
    # Optional: "none" turns off a model's step-by-step "thinking". Needed for
    # small local models, where thinking is slow and can crowd out the answer.
    llm_reasoning_effort: str = ""


settings = Settings()
