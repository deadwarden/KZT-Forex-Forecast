from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    anthropic_api_key: str = ""
    redis_url: str = "redis://localhost:6379/0"
    port: int = 8000
    rates_refresh_interval: int = 21600  # 6h
    ai_cache_ttl: int = 3600             # 1h
    rates_cache_ttl: int = 21600         # 6h
    allowed_origins: list[str] = [
        "https://deadwarden.github.io",
        "http://localhost:8000",
        "http://localhost:3000",
        "http://127.0.0.1:8000",
    ]
    nbk_rates_url: str = "https://nationalbank.kz/rss/get_rates.cfm?rates=1"
    exchange_rate_fallback_url: str = "https://open.er-api.com/v6/latest/KZT"
    alpha_vantage_key: str = "demo"


settings = Settings()
