"""The numbers of the workshop of A1 chapter 4: the clerk, the biscuits, the shadow, the puzzles and the three arrows."""
from fractions import Fraction as Q
from itertools import product
from math import isclose, pi, sin

# the applicants of the play: the same rules are in play.js
APPLICANTS = {
    'streets': lambda x, y: x == 0 or y == 0, 'quarter': lambda x, y: x >= 0 and y >= 0, 'disc': lambda x, y: x * x + y * y <= 4,
    'line one': lambda x, y: x + y == 1, 'whole': lambda x, y: Q(x).denominator == Q(y).denominator == 1,
    'knobs': lambda x, y: x == y, 'king': lambda x, y: x == y == 0,
}
GOOD = ('knobs', 'king')

NINE = ((1, 0, 1), (0, 0, 1), (1, 1, 1))
TURNED = (1, 2)  # row and column, counted from 0

SUN = (1, 0, 2)
SHORT, LONG, MARK = (3, 0, 2), (4, 0, 4), (2, 0)
ARROWS = ((2, 1), (1, 2), (3, 3))


def square(nine):
    """A fourth biscuit in each row and column, so that each row and each column has an even number of ones."""
    rows = [(*row, sum(row) % 2) for row in nine]
    return (*rows, tuple(sum(col) % 2 for col in zip(*rows, strict=True)))


def turn(table, *places):
    return tuple(tuple(d ^ ((r, c) in places) for c, d in enumerate(row)) for r, row in enumerate(table))


def odd(table):
    return [r for r, row in enumerate(table) if sum(row) % 2], [c for c, col in enumerate(zip(*table, strict=True)) if sum(col) % 2]


def shadow(x, y, z):
    """The sun stands in the direction SUN, and the shadow falls on the paper z = 0."""
    return x - Q(z, 2), y


def lamp(x, y, z, high=4):
    """The shadow from a lamp that hangs at (0, 0, high), or None if the tip is as high as the lamp."""
    return None if z >= high else (Q(x * high, high - z), Q(y * high, high - z))


def times(matrix, v):
    return tuple(sum(a * x for a, x in zip(row, v, strict=True)) for row in matrix)


if __name__ == '__main__':
    grid = list(product(range(-4, 5), range(-3, 4)))
    for name, ok in APPLICANTS.items():
        members = [p for p in grid if ok(*p)]
        out = [(a * u[0], a * u[1]) for u in members for a in (-1, Q(1, 2), 2, 0)] + [(u[0] + v[0], u[1] + v[1]) for u in members for v in members]
        # the buttons of the play find a bad example for each applicant that is not a subspace
        assert all(ok(*p) for p in out) == (name in GOOD), name
        assert all(abs(x) <= 8 and abs(y) <= 6 for x, y in out)
    # the bad results that the text prints
    bad = {'streets': (2, 3), 'quarter': (-3, -2), 'disc': (4, 0), 'line one': (0, 0), 'whole': (Q(3, 2), Q(1, 2))}
    assert set(bad) | set(GOOD) == set(APPLICANTS) and not any(APPLICANTS[name](*p) for name, p in bad.items())
    whole = [p for p in grid if APPLICANTS['whole'](*p)]
    assert whole == grid and all(APPLICANTS['whole'](a * x, a * y) for x, y in whole for a in (-1, 2, 0))

    table = square(NINE)
    assert table == ((1, 0, 1, 0), (0, 0, 1, 1), (1, 1, 1, 1), (0, 1, 1, 0)) and odd(table) == ([], [])
    assert odd(turn(table, TURNED)) == ([1], [2])
    assert all(odd(turn(table, (r, c))) == ([r], [c]) for r in range(4) for c in range(4))
    assert odd(turn(table, (1, 0), (1, 2))) == ([], [0, 2])
    assert odd(turn(table, (0, 0), (1, 2))) == odd(turn(table, (0, 2), (1, 0))) == ([0, 1], [0, 2])
    assert odd(turn(table, (0, 0), (0, 2), (1, 0), (1, 2))) == ([], [])
    # the nine biscuits are free, and the seven others are decided
    good = [square((n[:3], n[3:6], n[6:])) for n in product((0, 1), repeat=9)]
    assert len(set(good)) == 512 == 2 ** 9 and all(odd(t) == ([], []) for t in good)

    assert shadow(*SUN) == shadow(2, 0, 4) == (0, 0) and shadow(*SHORT) == shadow(*LONG) == MARK
    assert tuple(b - a for a, b in zip(SHORT, LONG, strict=True)) == SUN

    assert lamp(1, 0, 2) == (2, 0) and lamp(2, 0, 4) is None

    # puzzles 1 to 3
    assert Q(3) ** -2 == Q(1, 9)

    def half_way(a, v):
        return a * v[0], v[1]

    u, v, a, b = (3, 2), (-1, 5), 2, 7
    assert half_way(a, half_way(b, v)) == half_way(a * b, v) and half_way(1, v) == v
    assert half_way(a, (u[0] + v[0], u[1] + v[1])) == tuple(p + q for p, q in zip(half_way(a, u), half_way(a, v), strict=True))
    assert half_way(2, u) == (6, 2) and tuple(2 * p for p in half_way(1, u)) == (6, 4)
    assert all(isclose(-sin(pi * (t - 4) / 4), sin(pi * t / 4), abs_tol=1e-12) for t in range(9))
    # puzzle 5
    assert tuple(2 * p - q for p, q in zip((1, 1, 1), (1, 0, -1), strict=True)) == (1, 2, 3)
    # puzzle 6
    m = ((1, 1, 0), (0, 1, 1), (1, 2, 1))
    assert times(m, (1, -1, 1)) == (0, 0, 0) and times(m, (1, 0, 1)) == times(m, (0, 1, 0)) == (1, 1, 2)
    # puzzle 7
    n = ((0, 1), (0, 0))
    assert times(n, (5, 0)) == (0, 0) and times(n, (3, 7)) == (7, 0)
    # puzzle 9: the clock with three hours
    assert 2 * 2 % 3 == 1
    lines = {frozenset((c * x % 3, c * y % 3) for c in range(3)) for x, y in product(range(3), repeat=2) if (x, y) != (0, 0)}
    assert len(lines) == 4 and all(len(line) == 3 for line in lines)
    # puzzle 10
    four = ((1, 0), (1, 1), (1, 2), (1, 3))
    assert all(p[0] * q[1] != p[1] * q[0] for i, p in enumerate(four) for q in four[i + 1:])
    # the next door: each two of the three arrows have the whole plane as their span
    assert all(p[0] * q[1] != p[1] * q[0] for i, p in enumerate(ARROWS) for q in ARROWS[i + 1:])
    print('ok')
