from datetime import datetime

from fastapi import APIRouter, HTTPException

from app.models.schemas import MacroItem, MacroResponse
from app.services.macro import get_currency
from app.services.rates import get_last_updated

router = APIRouter()


@router.get("/api/macro/{currency}", response_model=MacroResponse)
async def get_macro(currency: str) -> MacroResponse:
    meta = get_currency(currency.upper())
    if not meta:
        raise HTTPException(status_code=404, detail=f"Currency {currency} not found")
    updated_at = get_last_updated() or datetime.utcnow()
    return MacroResponse(
        currency=meta.code,
        indicators=[
            MacroItem(name=m.name, value=m.value, trend=m.trend)
            for m in meta.macro_indicators
        ],
        updated_at=updated_at,
    )
