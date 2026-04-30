from __future__ import annotations

from dataclasses import dataclass

from .domain import Direction, Instruction, Plateau, Position


@dataclass(frozen=True, slots=True)
class RoverSpec:
    start_position: Position
    start_direction: Direction
    program: tuple[Instruction, ...]


def _non_empty_lines(text: str) -> list[str]:
    return [ln.strip() for ln in text.splitlines() if ln.strip()]


def parse_input(text: str) -> tuple[Plateau, list[RoverSpec]]:
    """
    Parse input text into domain objects.

    Format:
      <maxX> <maxY>
      <x> <y> <dir>
      <program>
      ...
    """
    lines = _non_empty_lines(text)
    if not lines:
        raise ValueError("Empty input")

    try:
        max_x_str, max_y_str = lines[0].split()
        plateau = Plateau(max_x=int(max_x_str), max_y=int(max_y_str))
    except Exception as exc:
        raise ValueError(f"Invalid plateau line: {lines[0]!r}") from exc

    rest = lines[1:]
    if len(rest) % 2 != 0:
        raise ValueError("Rover definitions must come in pairs: position line + program line")

    specs: list[RoverSpec] = []
    for i in range(0, len(rest), 2):
        pos_line = rest[i]
        prog_line = rest[i + 1]

        try:
            x_str, y_str, d_str = pos_line.split()
            start_position = Position(int(x_str), int(y_str))
            start_direction = Direction(d_str)
        except Exception as exc:
            raise ValueError(f"Invalid rover position line: {pos_line!r}") from exc

        try:
            program = tuple(Instruction.from_char(ch) for ch in prog_line.strip())
        except Exception as exc:
            raise ValueError(f"Invalid rover program line: {prog_line!r}") from exc

        specs.append(
            RoverSpec(
                start_position=start_position,
                start_direction=start_direction,
                program=program,
            )
        )

    return plateau, specs
