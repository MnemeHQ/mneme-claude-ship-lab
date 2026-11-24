"""Payments internals. Private to the payments package."""


def ledger_sum(amounts_cents: list[int]) -> int:
    if any(a < 0 for a in amounts_cents):
        raise ValueError("negative amount")
    return sum(amounts_cents)
