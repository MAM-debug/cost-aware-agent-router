
import pytest
from pydantic import SecretStr, ValidationError
from dotenv import load_dotenv

from app.config import Settings


def test_settings_load_environment_variables(monkeypatch):
    monkeypatch.setattr("app.config.load_dotenv", lambda **kwargs: None)

    monkeypatch.setenv("GEMINI_API_KEY", "test-gemini-key")
    monkeypatch.setenv("GROQ_API_KEY", "test-groq-key")
    monkeypatch.setenv("APP_ENV", "development")
    monkeypatch.setenv("LOG_LEVEL", "INFO")

    settings = Settings.from_environment()

    assert settings.gemini_api_key.get_secret_value() == "test-gemini-key"
    assert settings.groq_api_key.get_secret_value() == "test-groq-key"
    assert settings.app_env == "development"
    assert settings.log_level == "INFO"


def test_settings_allow_missing_api_keys(monkeypatch):
    monkeypatch.setattr("app.config.load_dotenv", lambda **kwargs: None)

    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    monkeypatch.delenv("GROQ_API_KEY", raising=False)
    monkeypatch.delenv("APP_ENV", raising=False)
    monkeypatch.delenv("LOG_LEVEL", raising=False)

    settings = Settings.from_environment()

    assert settings.gemini_api_key is None
    assert settings.groq_api_key is None
    assert settings.app_env == "development"
    assert settings.log_level == "INFO"


def test_secret_keys_are_masked():
    secret = SecretStr("my-secret-api-key")

    assert str(secret) == "**********"


def test_settings_mask_api_keys():
    settings = Settings(
        gemini_api_key="my-secret-api-key",
        groq_api_key="another-secret",
    )

    assert str(settings.gemini_api_key) == "**********"
    assert str(settings.groq_api_key) == "**********"

    assert "my-secret-api-key" not in repr(settings)
    assert "another-secret" not in repr(settings)


@pytest.mark.parametrize(
    "app_env",
    ["development", "testing", "production"],
)
def test_settings_accept_valid_app_environments(app_env):
    settings = Settings(app_env=app_env)

    assert settings.app_env == app_env


def test_settings_reject_invalid_app_environment():
    with pytest.raises(ValidationError):
        Settings(app_env="invalid-mode")


@pytest.mark.parametrize(
    "log_level",
    ["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"],
)
def test_settings_accept_valid_log_levels(log_level):
    settings = Settings(log_level=log_level)

    assert settings.log_level == log_level


def test_settings_reject_invalid_log_level():
    with pytest.raises(ValidationError):
        Settings(log_level="INVALID")

def test_settings_from_environment_reject_invalid_app_env(monkeypatch):
    monkeypatch.setattr("app.config.load_dotenv", lambda **kwargs: None)
    monkeypatch.setenv("APP_ENV", "invalid-mode")

    with pytest.raises(ValidationError):
        Settings.from_environment()


def test_settings_from_environment_reject_invalid_log_level(monkeypatch):
    monkeypatch.setattr("app.config.load_dotenv", lambda **kwargs: None)
    monkeypatch.setenv("LOG_LEVEL", "INVALID")

    with pytest.raises(ValidationError):
        Settings.from_environment()

def test_settings_treat_whitespace_api_keys_as_missing(monkeypatch):
    monkeypatch.setattr("app.config.load_dotenv", lambda **kwargs: None)

    monkeypatch.setenv("GEMINI_API_KEY", "   ")
    monkeypatch.setenv("GROQ_API_KEY", "   ")

    settings = Settings.from_environment()

    assert settings.gemini_api_key is None
    assert settings.groq_api_key is None


def test_environment_variables_take_precedence(monkeypatch):
    monkeypatch.setattr("app.config.load_dotenv", lambda **kwargs: None)

    monkeypatch.setenv("APP_ENV", "production")

    settings = Settings.from_environment()

    assert settings.app_env == "production"


def test_settings_load_values_from_dotenv(monkeypatch, tmp_path):
    env_file = tmp_path / ".env"
    env_file.write_text(
        "APP_ENV=testing\nLOG_LEVEL=DEBUG\n",
        encoding="utf-8",
    )

    monkeypatch.delenv("APP_ENV", raising=False)
    monkeypatch.delenv("LOG_LEVEL", raising=False)

    monkeypatch.setattr(
        "app.config.load_dotenv",
        lambda **kwargs: load_dotenv(dotenv_path=env_file, **kwargs),
    )

    settings = Settings.from_environment()

    assert settings.app_env == "testing"
    assert settings.log_level == "DEBUG"
