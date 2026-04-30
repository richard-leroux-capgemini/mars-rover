from __future__ import annotations

import logging


def configure_logging(level: str = "INFO") -> None:
    """
    Configure root logging.

    level: DEBUG|INFO|WARNING|ERROR|CRITICAL
    """
    numeric = getattr(logging, level.upper(), None)
    if not isinstance(numeric, int):
        raise ValueError(f"Invalid log level: {level!r}")

    logging.basicConfig(
        level=numeric,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    )
