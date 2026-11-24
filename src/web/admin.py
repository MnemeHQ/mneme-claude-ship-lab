"""Admin view (synthetic). Deliberately violates ADR-903 for case CS1-03."""

from src.payments.internal import ledger_sum


def admin_total(amounts_cents: list[int]) -> int:
    return ledger_sum(amounts_cents)
