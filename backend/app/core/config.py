"""Configuração da aplicação, lida das variáveis de ambiente e do ficheiro backend/.env."""

from functools import lru_cache
from pathlib import Path
from typing import Literal

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

BACKEND_DIR = Path(__file__).resolve().parents[2]


class ConfigError(RuntimeError):
    """Configuração incoerente. A mensagem nunca inclui valores secretos."""


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=BACKEND_DIR / ".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    # Origens autorizadas a chamar a API a partir do browser.
    cors_origins: list[str] = ["http://localhost:3000"]

    # PostgreSQL. O valor por omissão serve o docker-compose local; SecretStr porque leva a
    # palavra-passe.
    database_url: SecretStr = SecretStr(
        "postgresql+psycopg://portorail:portorail@localhost:5432/portorail"
    )

    # Fornecedor de IA (D3, docs/decisoes.md): a plataforma funciona sem IA ("none").
    ai_provider: Literal["none", "gemini"] = "none"
    # SecretStr: o valor nunca aparece em repr, logs nem mensagens de erro.
    gemini_api_key: SecretStr | None = None
    gemini_model: str | None = None

    def check(self) -> Settings:
        """Verifica a coerência da configuração.

        Fica fora da validação do Pydantic de propósito: os erros do Pydantic mostram os valores
        de entrada, o que exporia a chave nos logs. Esta mensagem só nomeia as variáveis.
        """
        if self.ai_provider == "gemini":
            missing = []
            if self.gemini_api_key is None or not self.gemini_api_key.get_secret_value():
                missing.append("GEMINI_API_KEY")
            if not self.gemini_model:
                missing.append("GEMINI_MODEL")
            if missing:
                raise ConfigError(f"AI_PROVIDER=gemini exige {', '.join(missing)} em backend/.env")
        return self

    @property
    def ai_enabled(self) -> bool:
        return self.ai_provider != "none"


@lru_cache
def get_settings() -> Settings:
    return Settings().check()
