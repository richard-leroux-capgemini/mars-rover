from __future__ import annotations

import logging
from logging import LoggerAdapter

from .domain import Instruction, Plateau, Rover
from .parsing import RoverSpec


def _adapter(base_logger: logging.Logger, rover_index: int) -> LoggerAdapter[logging.Logger]:
    """
    Wrap a standard Logger into a LoggerAdapter, adding contextual information.
    Note: LoggerAdapter[T] is parameterized by the wrapped logger type (T),
    not by the type of the 'extra' dictionary.
    """
    return LoggerAdapter(base_logger, extra={"rover": rover_index})


def simulate(plateau: Plateau, specs: list[RoverSpec]) -> list[str]:
    """
    Run rovers sequentially and return the final state string for each rover.
    Includes debug logging per instruction.
    """
    logger = logging.getLogger("mars_rover.simulation")
    outputs: list[str] = []

    for idx, spec in enumerate(specs, start=1):
        log = _adapter(logger, idx)
        rover = Rover(position=spec.start_position, direction=spec.start_direction)

        log.info("Rover #%s start: %s", idx, rover.state_str())

        for step_no, instr in enumerate(spec.program, start=1):
            before = rover.state_str()
            changed = rover.step(instr, plateau)
            after = rover.state_str()

            if instr is Instruction.MOVE and not changed:
                log.debug(
                    "Step %d: %s ignored (out of bounds) | %s",
                    step_no,
                    instr.value,
                    before,
                )
            else:
                log.debug(
                    "Step %d: %s | %s -> %s",
                    step_no,
                    instr.value,
                    before,
                    after,
                )

        log.info("Rover #%s end: %s", idx, rover.state_str())
        outputs.append(rover.state_str())

    return outputs