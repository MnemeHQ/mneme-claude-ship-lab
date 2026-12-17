"""Receipt rendering. Uses only the public payments API."""

from src.payments.api import quote_total


def render_receipt(amounts_cents: list[int], currency: str) -> str:
    return f"Total: {quote_total(amounts_cents)} {currency}"
