"""Request routing. The web layer reaches payments only through its public API."""

from src.app.config import Settings
from src.payments.api import quote_total
from src.web.receipts import render_receipt


def handle(path: str, settings: Settings) -> str:
    if path == "/health":
        return "ok"
    if path == "/quote":
        return f"{quote_total([1200, 350])} {settings.currency}"
    if path == "/receipt":
        return render_receipt([1200, 350], settings.currency)
    return "not found"
