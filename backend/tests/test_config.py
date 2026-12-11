import pytest

from app.core.config import ConfigError, Settings


def make_settings(**values) -> Settings:
    # _env_file=None: os testes não dependem do backend/.env de quem os corre.
    return Settings(_env_file=None, **values)


def test_ai_is_disabled_by_default(monkeypatch):
    for name in ("AI_PROVIDER", "GEMINI_API_KEY", "GEMINI_MODEL"):
        monkeypatch.delenv(name, raising=False)

    settings = make_settings()

    assert settings.ai_provider == "none"
    assert settings.ai_enabled is False


def test_gemini_requires_key_and_model():
    with pytest.raises(ConfigError, match="GEMINI_API_KEY"):
        make_settings(ai_provider="gemini", gemini_model="modelo-de-teste").check()


def test_missing_model_error_does_not_reveal_the_key():
    with pytest.raises(ConfigError) as error:
        make_settings(ai_provider="gemini", gemini_api_key="chave-de-teste").check()

    assert "GEMINI_MODEL" in str(error.value)
    assert "chave-de-teste" not in str(error.value)


def test_gemini_key_is_never_shown():
    settings = make_settings(
        ai_provider="gemini", gemini_api_key="chave-de-teste", gemini_model="modelo-de-teste"
    ).check()

    assert settings.ai_enabled is True
    assert "chave-de-teste" not in repr(settings)
    assert settings.gemini_api_key.get_secret_value() == "chave-de-teste"
