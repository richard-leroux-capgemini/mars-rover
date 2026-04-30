# Mars Rover (Python) — Technical Overview

This repository implements the classic **Mars Rover kata**: a small simulation where robotic rovers navigate a
rectangular plateau on a grid based on simple commands.

The project is intentionally structured as a **small Python package** with a clear separation between:

* the **domain logic** (movement rules),
* the **input parsing** (text → domain objects),
* the **simulation orchestration** (run rovers sequentially),
* the **CLI layer** (Typer),
* and **logging** for traceability and debugging.

***

## Problem Summary

* The plateau is a rectangular grid defined by its upper-right corner `(max_x, max_y)`.  
  The lower-left corner is assumed to be `(0, 0)`.

* Each rover has:
    * a position `(x, y)` and
    * a heading (`N`, `E`, `S`, `W`).

* NASA sends a program string composed of:
    * `L`: rotate 90° left
    * `R`: rotate 90° right
    * `M`: move forward one grid cell (same heading)

* **Boundary rule (chosen behavior):**
    * If a `M` instruction would move a rover **outside the plateau**, the move is **ignored** (the rover stays in
      place).

* Rovers are executed **sequentially**: rover #2 starts only after rover #1 has finished.

***

## Example

Input:

```text
5 5
1 2 N
LMLMLMLMM
3 3 E
MMRMMRMRRM
```

Output:

```text
1 3 N
5 1 E
```

***

## Project Layout

```text
src/mars_rover/
  cli.py             # Typer CLI entrypoint
  domain.py          # Core domain model + movement rules
  parsing.py         # Input parsing (text -> Plateau + RoverSpec)
  simulation.py      # Orchestrates rover execution, logging per step
  logging_config.py  # Logging configuration

tests/
  test_integration.py
  test_bounds.py
  test_turning.py
```

### Responsibilities

* **`domain.py`**  
  Contains the pure business rules: directions, instructions, plateau bounds, rover step/run logic.

* **`parsing.py`**  
  Parses the input file format and validates it. Produces strongly-typed domain objects.

* **`simulation.py`**  
  Runs each rover sequentially, applies the program, returns final states, and logs execution.

* **`cli.py`**  
  User-facing interface. Reads the input file, configures logging, prints final rover states.

* **`logging_config.py`**  
  Central place to define log level and log formatting.

***

## Requirements

* Python **3.13+**
* Managed with **uv**
* Dependencies:
    * `typer` (runtime)
    * `pytest`, `ruff`, `mypy` (development)

***

## Setup (uv)

Install/sync dependencies:

```bash
uv sync
```

> If you’ve already added dependencies with `uv add`, `uv sync` will create/update `.venv` accordingly.

***

## Quality Checks

Run formatting, linting, type checks, and tests:

```bash
uv run ruff format .
uv run ruff check .
uv run mypy .
uv run pytest -q
```

***

## Running the CLI

### Basic run

```bash
uv run mars-rover input.txt
```

### With verbose debugging logs

```bash
uv run mars-rover input.txt --log-level DEBUG
```

### Log levels

Supported values:

* `DEBUG`
* `INFO` (default)
* `WARNING`
* `ERROR`
* `CRITICAL`

***

## Input File Format

The input file must follow this structure:

1. Plateau upper-right coordinates:

```text
<maxX> <maxY>
```

2. For each rover, two lines:

* Initial position:

```text
<x> <y> <heading>
```

* Program instructions:

```text
<sequence of L/R/M>
```

Example:

```text
5 5
1 2 N
LMLMLMLMM
```

***

## Design Notes (Technical)

### Domain-first approach

The rover movement rules are isolated in `domain.py`.  
This keeps the logic:

* unit-testable,
* independent of CLI concerns,
* and easy to extend (e.g., collision rules, obstacles, different boundary policies).

### Strict typing

The project is designed to pass `mypy` in strict mode:

* explicit return types in tests,
* fully-typed containers (`list[str]`, `tuple[Instruction, ...]`, etc.),
* modern enums (`StrEnum`) for clarity and safety.

### Logging

The simulation logs:

* rover start/end states at `INFO`,
* per-instruction transitions at `DEBUG`,
* and explicitly notes when a move is ignored due to plateau bounds.

***

## Development Tips

* Use `--log-level DEBUG` to understand the simulation step-by-step.
* Add new behaviors (e.g., collision checks) in `simulation.py` while keeping rover movement rules in `domain.py`.
