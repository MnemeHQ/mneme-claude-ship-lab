"""Static settings for the synthetic lab application."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    name: str = "claude-ship-lab"
    currency: str = "EUR"
