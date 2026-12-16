from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):

    # OpenAI Configuration
    OPENAI_API_KEY: str
    OPEN_AI_DEFAULT_MODEL: str

    # Anthropic Configuration
    ANTHROPIC_API_KEY: str
    ANTHROPIC_DEFAULT_MODEL: str

    # LLM Configuration
    DEFAULT_LLM_PROVIDER: str

    # Database Configuration
    DB_HOST: str
    DB_USER: str
    DB_PORT: int = 3306
    DB_PASSWORD: str = ""
    DB_NAME: str

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=True,
        extra="ignore"
    )


settings = Settings()