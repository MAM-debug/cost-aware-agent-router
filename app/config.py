
import os
from typing import Literal

from dotenv import load_dotenv
from pydantic import BaseModel, ConfigDict, SecretStr


class Settings(BaseModel):
    model_config = ConfigDict(extra="forbid")

    gemini_api_key: SecretStr | None = None
    groq_api_key: SecretStr | None = None

    app_env: Literal["development", "testing", "production"] = "development"

    log_level: Literal[
        "DEBUG",
        "INFO",
        "WARNING",
        "ERROR",
        "CRITICAL",
    ] = "INFO"

    @classmethod
    def from_environment(cls) -> "Settings":
        load_dotenv(override=False)

        def read_secret(name: str) -> str | None:
            value = os.getenv(name, "").strip()
            return value or None

        return cls(
            gemini_api_key=read_secret("GEMINI_API_KEY"),
            groq_api_key=read_secret("GROQ_API_KEY"),
            app_env=os.getenv("APP_ENV", "development").strip(),
            log_level=os.getenv("LOG_LEVEL", "INFO").strip(),
        )
