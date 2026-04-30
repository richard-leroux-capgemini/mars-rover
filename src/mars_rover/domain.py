from __future__ import annotations

from collections.abc import Iterable
from dataclasses import dataclass
from enum import StrEnum


class Instruction(StrEnum):
    LEFT = "L"
    RIGHT = "R"
    MOVE = "M"

    @classmethod
    def from_char(cls, ch: str) -> Instruction:
        try:
            return cls(ch)
        except ValueError as exc:
            raise ValueError(
                f"Invalid instruction: {ch!r} (allowed: L, R, M)"
            ) from exc


class Direction(StrEnum):
    N = "N"
    E = "E"
    S = "S"
    W = "W"

    def left(self) -> Direction:
        return LEFT_TURN[self]

    def right(self) -> Direction:
        return RIGHT_TURN[self]

    @property
    def vector(self) -> tuple[int, int]:
        return MOVE_VECTOR[self]


LEFT_TURN: dict[Direction, Direction] = {
    Direction.N: Direction.W,
    Direction.W: Direction.S,
    Direction.S: Direction.E,
    Direction.E: Direction.N,
}

RIGHT_TURN: dict[Direction, Direction] = {
    Direction.N: Direction.E,
    Direction.E: Direction.S,
    Direction.S: Direction.W,
    Direction.W: Direction.N,
}

MOVE_VECTOR: dict[Direction, tuple[int, int]] = {
    Direction.N: (0, 1),
    Direction.E: (1, 0),
    Direction.S: (0, -1),
    Direction.W: (-1, 0),
}


@dataclass(frozen=True, slots=True)
class Position:
    x: int
    y: int

    def moved(self, dx: int, dy: int) -> Position:
        return Position(self.x + dx, self.y + dy)


@dataclass(frozen=True, slots=True)
class Plateau:
    max_x: int
    max_y: int

    def contains(self, pos: Position) -> bool:
        return 0 <= pos.x <= self.max_x and 0 <= pos.y <= self.max_y


@dataclass(slots=True)
class Rover:
    position: Position
    direction: Direction

    def step(self, instr: Instruction, plateau: Plateau) -> bool:
        """
        Apply a single instruction.

        Returns:
            True  -> rover state changed
            False -> instruction had no effect

        Rule:
            If MOVE would leave the plateau, the move is ignored.
        """
        if instr is Instruction.LEFT:
            self.direction = self.direction.left()
            return True

        if instr is Instruction.RIGHT:
            self.direction = self.direction.right()
            return True

        if instr is Instruction.MOVE:
            dx, dy = self.direction.vector
            candidate = self.position.moved(dx, dy)
            if plateau.contains(candidate):
                self.position = candidate
                return True
            return False

        raise ValueError(f"Unknown instruction: {instr!r}")

    def run(self, program: Iterable[Instruction], plateau: Plateau) -> None:
        for instr in program:
            self.step(instr, plateau)

    def state_str(self) -> str:
        return f"{self.position.x} {self.position.y} {self.direction.value}"
