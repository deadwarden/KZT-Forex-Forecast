from apscheduler.schedulers.asyncio import AsyncIOScheduler

from app.services.rates import refresh_rates, fetch_brent_price

scheduler = AsyncIOScheduler()


def start_scheduler() -> None:
    scheduler.add_job(refresh_rates, "interval", seconds=21600, id="refresh_rates")
    scheduler.add_job(fetch_brent_price, "interval", seconds=21600, id="refresh_brent")
    scheduler.start()


def stop_scheduler() -> None:
    scheduler.shutdown(wait=False)
