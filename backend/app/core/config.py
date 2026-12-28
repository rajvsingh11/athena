import os

from dotenv import load_dotenv

load_dotenv()

class Settings:
    DATABASE_HOST: str = os.getenv("DATABASE_HOST", "localhost")
    DATABASE_PORT: int = int(os.getenv("DATABASE_PORT"))
    DATABASE_NAME: str = os.getenv("DATABASE_NAME", "athena_dev")
    DATABASE_USER: str = os.getenv("DATABASE_USER", "postgres")
    DATABASE_PASSWORD: str = os.getenv("DATABASE_PASSWORD")
    DATABASE_TEST: str= os.getenv("DATABASE_TEST", "athena_test")
    
    #Security settings
    JWT_SECRET_KEY: str = os.getenv(
    "JWT_SECRET_KEY"
    )

    JWT_ALGORITHM: str = os.getenv(
    "JWT_ALGORITHM",
    "HS256",
    )

    ACCESS_TOKEN_EXPIRE_MINUTES: int = int(
    os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "30")
    )

    INITIAL_ADMIN_EMAIL: str | None = os.getenv(
        "INITIAL_ADMIN_EMAIL"
    )

    # LLM Settings

    GROQ_API_KEY: str | None = os.getenv(
        "GROQ_API_KEY"
    )

    LLM_PROVIDER: str = os.getenv(
        "LLM_PROVIDER",
        "groq",
    )

    LLM_MODEL: str = os.getenv(
        "LLM_MODEL",
        "openai/gpt-oss-120b",
    )

    LLM_TEMPERATURE: float = float(
        os.getenv("LLM_TEMPERATURE", "0.2")
    )

    LLM_MAX_COMPLETION_TOKENS: int = int(
        os.getenv("LLM_MAX_COMPLETION_TOKENS", "2048")
    )

    LLM_REASONING_EFFORT: str = os.getenv(
        "LLM_REASONING_EFFORT",
        "medium",
    )

    LLM_TIMEOUT_SECONDS: int = int(
        os.getenv("LLM_TIMEOUT_SECONDS", "60")
    )

settings = Settings()