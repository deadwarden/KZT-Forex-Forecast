from datetime import datetime
from pydantic import BaseModel, field_validator


class MacroIndicator(BaseModel):
    name: str
    value: str
    trend: str  # "up" | "down" | "neutral"


class ForecastScenario(BaseModel):
    id: str
    label: str
    probability: float
    range_low: float
    range_high: float
    conditions: str

    @property
    def central(self) -> float:
        return round((self.range_low + self.range_high) / 2, 2)

    @field_validator("probability")
    @classmethod
    def prob_range(cls, v: float) -> float:
        if not 0 <= v <= 100:
            raise ValueError("probability must be 0–100")
        return v


class CurrencyMeta(BaseModel):
    code: str
    name: str
    flag: str
    current_rate: float
    rate_change_7d: float
    macro_indicators: list[MacroIndicator]
    scenarios: list[ForecastScenario]

    @field_validator("scenarios")
    @classmethod
    def probs_sum_to_100(cls, v: list[ForecastScenario]) -> list[ForecastScenario]:
        total = sum(s.probability for s in v)
        if not 98 <= total <= 102:
            raise ValueError(f"Probabilities must sum to ~100, got {total}")
        return v

    @property
    def expected_value(self) -> float:
        return round(sum(s.central * s.probability / 100 for s in self.scenarios), 2)


class ForecastRequest(BaseModel):
    currency: str
    horizon: str


class ForecastResponse(BaseModel):
    currency: str
    horizon: str
    analysis: str
    conclusion: str
    rate: float
    macro: dict[str, str]
    cached_at: datetime | None = None
    generated_at: datetime = datetime.utcnow()


class MacroItem(BaseModel):
    name: str
    value: str
    trend: str


class MacroResponse(BaseModel):
    currency: str
    indicators: list[MacroItem]
    updated_at: datetime


HORIZON_LABELS: dict[str, str] = {
    "1w": "1 неделя",
    "1m": "1 месяц",
    "3m": "3 месяца",
    "6m": "6 месяцев",
    "1y": "1 год",
}
