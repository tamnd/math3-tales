"""Each number of S5 2.4."""
from fractions import Fraction as F


def part(line, spaces):
    """Where the line stands if the line at 0 has the number 0 and there are so many spaces up to 1."""
    return F(line, spaces)


if __name__ == '__main__':
    lines = list(range(5))                                                      # the five lines of the jug: 0, 1, 2, 3, 4
    assert len(lines) == 5 and part(lines[3 - 1], 4) == F(1, 2)                 # the third line, if the bottom is called "one"
    assert part(3, 4) == F(3, 4) and len(lines[:3 + 1]) == 4                    # three spaces, four lines
    assert 60 * F(1, 4) == 15 and 60 * F(3, 4) == 45 and 12 * F(1, 4) == 3 and 12 * F(3, 4) == 9
    assert part(7, 10) == F(7, 10) and 7 + 1 == 8
    assert part(1, 4) == F(1, 4) and part(3, 4 + 1) == F(3, 5) != F(3, 4)
    assert F(5, 4) - 1 == F(1, 4) and 12 * (F(5, 4) - 1) == 3
    assert 2027 + 1292 - 1 > 3300                                               # the rod was made between 1319 and 1292 BCE
