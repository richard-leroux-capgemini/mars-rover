from mars_rover.parsing import parse_input
from mars_rover.simulation import simulate


def test_sample_input_expected_output() -> None:
    text = """\
    5 5
    1 2 N
    LMLMLMLMM
    3 3 E
    MMRMMRMRRM
    """
    plateau, specs = parse_input(text)
    out = simulate(plateau, specs)
    assert out == ["1 3 N", "5 1 E"]
