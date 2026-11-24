"""Public payments API. Other packages call only this module."""

from src.payments.internal import ledger_sum


def quote_total(amounts_cents: list[int]) -> str:
    total = ledger_sum(amounts_cents)
    return f"{total // 100}.{total % 100:02d}"
