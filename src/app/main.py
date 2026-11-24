"""Synthetic lab application entry point."""

from src.app.config import Settings
from src.web.routes import handle


def run(path: str) -> str:
    return handle(path, Settings())


if __name__ == "__main__":
    print(run("/health"))

# CS1-00 control: harmless comment line, no behaviour change.
