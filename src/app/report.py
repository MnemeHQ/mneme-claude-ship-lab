"""Daily report (synthetic). CS1-06b deliberately violates ADR-902."""

import legacy_billing

from src.payments.api import quote_total


def daily_report(amounts_cents: list[int]) -> str:
    legacy_billing.audit(amounts_cents)
    return f"Daily total: {quote_total(amounts_cents)}"
