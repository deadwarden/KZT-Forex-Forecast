from datetime import datetime

from fastapi import APIRouter, HTTPException, Request

from app.cache import cache_get, cache_set, make_forecast_key
from app.config import settings
from app.models.schemas import ForecastRequest, ForecastResponse
from app.services.ai_analyst import get_analysis
from app.services.macro import get_currency

router = APIRouter()


@router.post("/api/forecast", response_model=ForecastResponse)
async def forecast(request: Request, body: ForecastRequest) -> ForecastResponse:
    currency = body.currency.upper()
    horizon = body.horizon

    meta = get_currency(currency)
    if not meta:
        raise HTTPException(status_code=404, detail=f"Currency {currency} not found")

    cache_key = make_forecast_key(currency, horizon)
    cached = await cache_get(cache_key)
    if cached:
        cached["cached_at"] = cached.get("generated_at")
        return ForecastResponse(**cached)

    if not settings.anthropic_api_key:
        raise HTTPException(status_code=503, detail="AI analyst not configured")

    analysis, conclusion = await get_analysis(meta, horizon)

    macro_dict = {m.name: m.value for m in meta.macro_indicators}

    response = ForecastResponse(
        currency=currency,
        horizon=horizon,
        analysis=analysis,
        conclusion=conclusion,
        rate=meta.current_rate,
        macro=macro_dict,
        cached_at=None,
        generated_at=datetime.utcnow(),
    )

    await cache_set(cache_key, response.model_dump(), ttl=settings.ai_cache_ttl)
    return response
