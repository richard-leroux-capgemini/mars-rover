from mars_rover.domain import Direction, Instruction, Plateau, Position, Rover


def test_move_outside_plateau_is_ignored() -> None:
    plateau = Plateau(2, 2)
    rover = Rover(Position(0, 0), Direction.S)

    changed = rover.step(Instruction.MOVE, plateau)

    assert changed is False
    assert rover.position == Position(0, 0)
    assert rover.direction == Direction.S
