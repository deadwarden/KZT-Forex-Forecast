"""
Получение актуальных курсов валют к KZT.
Fallback-цепочка: НБ РК XML → ExchangeRate-API → статические данные.
"""

import xml.etree.ElementTree as ET
from datetime import datetime

import httpx

from app.config import settings
from app.services.macro import update_live_rate

_STATIC_FALLBACK = {
    "USD": 510.0, "EUR": 552.0, "RUB": 5.75,
    "CNY": 70.2,  "GBP": 648.0, "TRY": 14.8,
}

_last_brent: float = 72.4
_last_updated: datetime | None = None


async def fetch_rates_nbk() -> dict[str, float]:
    async with httpx.AsyncClient(timeout=10) as client:
        r = await client.get(settings.nbk_rates_url)
        r.raise_for_status()
        root = ET.fromstring(r.text)
        rates: dict[str, float] = {}
        for item in root.iter("item"):
            title = item.findtext("title", "")
            desc = item.findtext("description", "")
            if "/" in title:
                code = title.split("/")[0].strip().upper()
                try:
                    rates[code] = float(desc.replace(",", "."))
                except ValueError:
                    pass
        return rates


async def fetch_rates_fallback() -> dict[str, float]:
    async with httpx.AsyncClient(timeout=10) as client:
        r = await client.get(settings.exchange_rate_fallback_url)
        r.raise_for_status()
        data = r.json()
        kzt_rates = data.get("rates", {})
        result: dict[str, float] = {}
        for code in ("USD", "EUR", "RUB", "CNY", "GBP", "TRY"):
            if code in kzt_rates and kzt_rates[code] != 0:
                result[code] = round(1 / kzt_rates[code], 4)
        return result


async def fetch_brent_price() -> float:
    global _last_brent
    try:
        url = (
            "https://www.alphavantage.co/query"
            f"?function=BRENT&interval=monthly&apikey={settings.alpha_vantage_key}"
        )
        async with httpx.AsyncClient(timeout=10) as client:
            r = await client.get(url)
            data = r.json()
            series = data.get("data", [])
            if series:
                _last_brent = float(series[0]["value"])
    except Exception:
        pass
    return _last_brent


async def refresh_rates() -> None:
    global _last_updated
    rates: dict[str, float] = {}
    try:
        rates = await fetch_rates_nbk()
    except Exception:
        pass
    if not rates:
        try:
            rates = await fetch_rates_fallback()
        except Exception:
            pass
    if not rates:
        rates = _STATIC_FALLBACK.copy()

    for code, rate in rates.items():
        if code in _STATIC_FALLBACK:
            update_live_rate(code, rate)

    _last_updated = datetime.utcnow()


def get_last_brent() -> float:
    return _last_brent


def get_last_updated() -> datetime | None:
    return _last_updated
