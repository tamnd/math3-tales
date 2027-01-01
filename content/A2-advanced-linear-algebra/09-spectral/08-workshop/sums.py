"""The numbers of the workshop of A2 Chapter 9: plates on turned rods, a cube that is turned twice, a pack of paper, and the puzzles."""
from fractions import Fraction as F
from math import atan2, cos, degrees, hypot, isclose, radians, sin, sqrt

PLATES = [[[2, 1], [1, 2]], [[1, 1], [0, 2]], [[1, 1], [-1, 3]], [[0, -1], [1, 0]]]
SHEAR = [[1, 1], [0, 1]]
GOLD = (1 + sqrt(5)) / 2
# right x, away y, up z: tilt away sends up to away, spin to the left sends right to away
TILT = [[1, 0, 0], [0, 0, 1], [0, -1, 0]]
SPIN = [[0, -1, 0], [1, 0, 0], [0, 0, 1]]


def times(a, b):
    return [[sum(x * y for x, y in zip(row, column, strict=True)) for column in zip(*b, strict=True)] for row in a]


def flip(m):
    return [list(c) for c in zip(*m, strict=True)]


def run(m, v):
    return tuple(sum(x * y for x, y in zip(row, v, strict=True)) for row in m)


def dot(u, v):
    return sum(x * y for x, y in zip(u, v, strict=True))


def on_rods(m, angle):
    """The plate of m on rods turned by the angle in degrees."""
    c, s = cos(radians(angle)), sin(radians(angle))
    q = [[c, -s], [s, c]]
    return times(flip(q), times(m, q))


def faces():
    """The letters on top, in front and on the left at the start and after each of three rounds."""
    move, where = times(SPIN, TILT), {'A': (0, 0, 1), 'B': (0, -1, 0), 'C': (-1, 0, 0)}
    rows = []
    for _ in range(4):
        rows.append([next((a for a, v in where.items() if v == side), '?') for side in ((0, 0, 1), (0, -1, 0), (-1, 0, 0))])
        where = {a: run(move, v) for a, v in where.items()}
    return rows


if __name__ == '__main__':
    near = lambda a, b: all(isclose(x, y, abs_tol=1e-9) for r, q in zip(a, b, strict=True) for x, y in zip(r, q, strict=True))  # noqa: E731
    one3 = [[int(i == j) for j in range(3)] for i in range(3)]
    # the play
    assert near(on_rods(PLATES[0], 45), [[3, 0], [0, 1]]) and near(on_rods(PLATES[1], 45), [[2, 1], [0, 1]])
    assert near(on_rods(PLATES[2], 45), [[2, 2], [0, 2]]) and near(on_rods(PLATES[2], 135), [[2, 0], [-2, 2]])
    for m, (total, gap, squares) in zip(PLATES, ((4, 0, 10), (3, 1, 6), (4, 2, 12), (0, -2, 2)), strict=True):
        for k in range(181):
            (a, b), (c, d) = on_rods(m, k)
            assert isclose(a + d, total, abs_tol=1e-9) and isclose(b - c, gap, abs_tol=1e-9) and isclose(a * a + b * b + c * c + d * d, squares)
    zero = [[k for k in range(181) if abs(on_rods(m, k)[i][j]) < 1e-9] for m in PLATES for i, j in ((0, 1), (1, 0))]
    assert zero == [[45, 135], [45, 135], [90, 135], [0, 45, 180], [135], [45], [], []]
    # the cube
    assert faces() == [['A', 'B', 'C'], ['B', 'C', 'A'], ['C', 'A', 'B'], ['A', 'B', 'C']]
    move = times(SPIN, TILT)
    assert times(move, times(move, move)) == one3 and run(move, (-1, -1, 1)) == (-1, -1, 1) and sum(move[i][i] for i in range(3)) == 0
    other = times(TILT, SPIN)
    assert run(other, (1, -1, -1)) == (1, -1, -1) and times(other, times(other, other)) == one3
    assert times(SPIN, times(SPIN, times(SPIN, SPIN))) == one3
    # the pack of paper: arms 1.618 and 0.618, drawn at 58.3 degrees and found at 31.7
    assert times(flip(SHEAR), SHEAR) == [[1, 1], [1, 2]]
    u, v = (1, GOLD), (-GOLD, 1)
    a, b = run(SHEAR, u), run(SHEAR, v)
    assert isclose(dot(a, b), 0, abs_tol=1e-12) and isclose(hypot(*a) / hypot(*u), GOLD) and isclose(hypot(*b) / hypot(*v), 1 / GOLD)
    steep, low = degrees(atan2(u[1], u[0])), degrees(atan2(a[1], a[0]))
    assert round(steep, 1) == 58.3 and round(low, 1) == 31.7 and round(steep - low, 1) == 26.6
    assert round(GOLD ** 2, 3) == 2.618 and round(GOLD ** -2, 3) == 0.382
    assert round(4 * GOLD, 1) == 6.5 and round(4 / GOLD, 1) == 2.5 and dot(run(SHEAR, (1, 0)), run(SHEAR, (0, 1))) == 1
    # puzzles
    star = lambda m: [[complex(x).conjugate() for x in c] for c in zip(*m, strict=True)]  # noqa: E731
    checks = [[[1, 1], [-1, 1]], [[1, 1], [0, 2]], [[0, 1j], [1j, 0]], [[2, 1 + 1j], [1 - 1j, 3]]]
    assert [times(star(m), m) == times(m, star(m)) for m in checks] == [True, False, True, True]
    assert times(star(checks[2]), checks[2]) == [[1, 0], [0, 1]] and star(checks[3]) == checks[3] and star(checks[0]) != checks[0]
    s = [[1, 2], [-2, 5]]
    assert run(s, (1, 1)) == (3, 3) and near(on_rods(s, 45), [[3, 4], [0, 3]]) and 1 + 4 + 4 + 25 == 9 + 16 + 9 == 34
    assert run([[2, -1], [-1, 2]], (1, 1)) == (1, 1) and run([[2, -1], [-1, 2]], (1, -1)) == (3, -3)
    i = [[1, 1j], [-1j, 1]]
    assert run(i, (1, -1j)) == (2, -2j) and run(i, (1, 1j)) == (0, 0)
    cups = [[0, F(1, 2), F(1, 2)], [F(1, 2), 0, F(1, 2)], [F(1, 2), F(1, 2), 0]]
    tea = (6, 0, 0)
    for k in range(1, 11):
        tea = run(cups, tea)
        assert tea == tuple(2 + x * F(-1, 2) ** k for x in (4, -2, -2))
        if k == 1:
            assert tea == (0, 3, 3)
    assert F(-1, 2) ** 10 == F(1, 1024)
    t = [[2, 2], [-1, 1]]
    assert run(t, (1, 1)) == (4, 0) and run(t, (1, -1)) == (0, -2) and times(flip(t), t) == [[5, 3], [3, 5]]
    w = (1 / sqrt(2), 0, 1 / sqrt(2))
    assert isclose(sum(x * x * z for x, z in zip(w, (1, 1j, -1), strict=True)).real, 0)
    print('ok')
