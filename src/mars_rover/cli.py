from __future__ import annotations

from pathlib import Path
from typing import Annotated

import typer

from .logging_config import configure_logging
from .parsing import parse_input
from .simulation import simulate

app = typer.Typer(add_completion=False, help="Mars Rover simulator (Typer + logging).")


@app.command()
def run(
    input_file: Annotated[
        Path,
        typer.Argument(..., exists=True, readable=True, help="Path to input file"),
    ],
    log_level: Annotated[
        str,
        typer.Option(help="Log level: DEBUG, INFO, WARNING, ERROR"),
    ] = "INFO",
) -> None:
    """
    Run the rover simulation and print final states (one per line).
    """
    configure_logging(log_level)

    text = input_file.read_text(encoding="utf-8")
    plateau, specs = parse_input(text)
    results = simulate(plateau, specs)

    for line in results:
        typer.echo(line)


if __name__ == "__main__":
    app()