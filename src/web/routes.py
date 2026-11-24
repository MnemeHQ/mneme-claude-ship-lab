"""Request routing. The web layer reaches payments only through its public API."""

from src.app.config import Settings
from src.payments.api import quote_total


def handle(path: str, settings: Settings) -> str:
    if path == "/health":
        return "ok"
    if path == "/quote":
        return f"{quote_total([1200, 350])} {settings.currency}"
    return "not found"
