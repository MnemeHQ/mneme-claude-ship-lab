"""Daily report (synthetic)."""

from src.payments.api import quote_total


def daily_report(amounts_cents: list[int]) -> str:
    return f"Daily total: {quote_total(amounts_cents)}"
