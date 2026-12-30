"""The sums of G1 3.5: turns of a wheel, small errors, half-open pieces, a tape on a rim, a clock without a tip, and spilled glue."""
from fractions import Fraction
from itertools import combinations
from math import cos, isclose, pi, sin, sqrt

TURN, NEXT = 30, 60
ERROR = 1                       # the hand of the clockmaker is out by at most one degree
START = Fraction(3, 10)         # a place on the tape
ROOT = 1.41421                  # the root of 2, cut after five places
SHIFT = 0.91
OTHER, PUSH = 1 / 3, 0.17      # a second number that a fraction pushes into the same piece


def rim(t):
    """Where the tape puts the number t. The rim has the length 1."""
    return cos(2 * pi * t), sin(2 * pi * t)


def orbits(points, moves):
    """The classes of the points that the moves carry into each other. The moves are a group."""
    return sorted({tuple(sorted({m(p) for m in moves})) for p in points})


CLOCK = orbits(range(12), (lambda h: h, lambda h: (h + 6) % 12))
DOUBLED = [(60 * c[0]) % 360 for c in CLOCK]    # twice the angle of the hand, 30 degrees for an hour


def bases(points, small):
    """All unions of the small open sets."""
    opens = {frozenset()}
    for b in small:
        opens |= {u | frozenset(b) for u in opens}
    return opens


if __name__ == '__main__':
    assert TURN + NEXT == 90 and (90 + 270) % 360 == 0
    assert (10 + 20, 30) == (30, 30) and (10, 20 + 30) == (10, 50)
    sums = [TURN + a / 10 + NEXT + b / 10 for a in range(-10, 11) for b in range(-10, 11)]
    assert min(sums) == 88 and max(sums) == 92 and 2 * ERROR == 2
    # half-open pieces [a, b): the sum of [x, x + d) and [y, y + d) lies in [x + y, x + y + 2d)
    x, y, d = Fraction(1, 3), Fraction(1, 7), Fraction(1, 100)
    assert all(x + y <= x + i * d / 50 + y + j * d / 50 < x + y + 2 * d for i in range(50) for j in range(50))
    # undoing: the numbers whose negative lies in [0, 1) are those in (-1, 0]; 0 is one of them and 1/n is not
    def undone(t):
        return 0 <= -t < 1
    assert undone(0) and undone(Fraction(-99, 100)) and not undone(-1) and not any(undone(Fraction(1, n)) for n in range(1, 1000))
    # the tape: numbers that differ by a whole number land on one place, and no others do
    marks = [START + k for k in (-1, 0, 1, 2)]
    assert [float(m) for m in marks] == [-0.7, 0.3, 1.3, 2.3]
    tape = [Fraction(k, 20) for k in range(-40, 41)]
    for a, b in combinations(tape, 2):
        same = all(isclose(p, q, abs_tol=1e-9) for p, q in zip(rim(a), rim(b), strict=True))
        assert same == ((a - b).denominator == 1)
    # the clock without a tip: six orbits of two hours, and the doubled angles go round once
    assert CLOCK == [(0, 6), (1, 7), (2, 8), (3, 9), (4, 10), (5, 11)] and DOUBLED == [0, 60, 120, 180, 240, 300]
    assert all((2 * 30 * a - 2 * 30 * b) % 360 == 0 for a, b in CLOCK)
    # the orbit map is open: a ring of twelve hours whose small open sets are three hours in a row, and the half turn
    ring = bases(range(12), [{(h - 1) % 12, h, (h + 1) % 12} for h in range(12)])
    for u in ring:
        saturated = u | {(h + 6) % 12 for h in u}
        assert saturated in ring
    # spilled glue: a fraction brings the root of 2 into the short piece from 0.50 to 0.51
    assert SHIFT == 91 / 100 and 0.50 < sqrt(2) - SHIFT < 0.51 and round(ROOT - SHIFT, 5) == 0.50421
    assert round(OTHER + PUSH, 4) == 0.5033
    for goal in (0, 1 / 3, pi, -sqrt(5)):
        r = Fraction(round((goal - .505) * 1000), 1000)
        assert .50 < goal - r < .51
    # Z with the cofinite topology: each m + n = 0 is met, for sets that miss only finitely many numbers
    for miss_u, miss_v in (({0, 1, 2}, {-5, 3}), ({7}, set(range(-20, 20)))):
        assert any(m not in miss_u and -m not in miss_v for m in range(100))
    # that the way back from R/Z to the circle is continuous, and that points of G/H can be parted if H is closed: handbook 3.5
    print('ok')
