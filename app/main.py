import json
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded
from slowapi.util import get_remote_address

from app.api.forecast import router as forecast_router
from app.api.macro import router as macro_router
from app.cache import init_redis
from app.config import settings
from app.scheduler import start_scheduler, stop_scheduler
from app.services.macro import get_all_currencies
from app.services.rates import refresh_rates

limiter = Limiter(key_func=get_remote_address)


@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_redis(settings.redis_url)
    await refresh_rates()
    start_scheduler()
    yield
    stop_scheduler()


app = FastAPI(title="KZT Forex Forecast", version="2.0.0", lifespan=lifespan)

app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.allowed_origins,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
)

app.include_router(forecast_router)
app.include_router(macro_router)

_static = Path(__file__).parent.parent / "static"
if _static.exists():
    app.mount("/static", StaticFiles(directory=str(_static)), name="static")


@app.get("/", response_class=HTMLResponse)
async def index():
    html_file = _static / "index.html"
    if html_file.exists():
        return HTMLResponse(content=html_file.read_text(encoding="utf-8"))
    return HTMLResponse("<h1>KZT Forecast API</h1><p>Frontend not found.</p>")


@app.get("/api/currencies")
async def currencies_snapshot():
    data = get_all_currencies()
    return JSONResponse({
        code: {
            "code": meta.code,
            "name": meta.name,
            "flag": meta.flag,
            "current_rate": meta.current_rate,
            "rate_change_7d": meta.rate_change_7d,
            "expected_value": meta.expected_value,
            "scenarios": [
                {
                    "id": s.id, "label": s.label, "probability": s.probability,
                    "range_low": s.range_low, "range_high": s.range_high,
                    "central": s.central, "conditions": s.conditions,
                }
                for s in meta.scenarios
            ],
            "macro_indicators": [
                {"name": m.name, "value": m.value, "trend": m.trend}
                for m in meta.macro_indicators
            ],
        }
        for code, meta in data.items()
    })


@app.get("/health")
async def health():
    return {"status": "ok", "version": "2.0.0"}
