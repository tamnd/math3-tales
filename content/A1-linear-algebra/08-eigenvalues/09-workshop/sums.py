"""Numbers of the workshop of A1 chapter 8: the machines of the play, the stocking, three pots of beans, ten puzzles and the three squares."""
from math import atan2, cos, degrees, isclose, pi, sin, sqrt

# the machines of the play: rows, and the lines that stay as {degrees: eigenvalue}
MACHINES = {
    'rubber': (((2, 1), (1, 2)), {45: 3, -45: 1}),
    'push': (((1, 1), (0, 1)), {0: 1}),
    'mirror': (((1, 0), (0, -1)), {0: 1, 90: -1}),
    'press': (((2, 0), (1, 1)), {45: 2, 90: 1}),
    'quarter': (((0, -1), (1, 0)), {}),
}
STOCKING = ((1.5, 0), (0, .8))
P = ((.5, 0, .5), (.5, .5, 0), (0, .5, .5))


def go(m, v):
    return tuple(sum(a * b for a, b in zip(r, v, strict=True)) for r in m)


def times(a, b):
    columns = [go(a, c) for c in zip(*b, strict=True)]
    return tuple(zip(*columns, strict=True))


def passes(m, v, n):
    out = [v]
    for _ in range(n):
        out.append(go(m, out[-1]))
    return out


def pot(factor, beans, rounds):
    """Whole beans: after each round the number is rounded to the nearest bean."""
    out = [beans]
    for _ in range(rounds):
        out.append(int(out[-1] * factor + .5))
    return out


POTS = [pot(f, 25, 6) for f in (1.2, 1, .8)]

if __name__ == '__main__':
    for m, lines in MACHINES.values():
        for deg, value in lines.items():
            v = cos(deg * pi / 180), sin(deg * pi / 180)
            assert all(isclose(a, value * b, abs_tol=1e-12) for a, b in zip(go(m, v), v, strict=True))
        (a, b), (c, d) = m
        assert (a - d) ** 2 + 4 * b * c > 0 if len(lines) == 2 else (a - d) ** 2 + 4 * b * c <= 0
    slanted = [round(degrees(atan2(y, x)), 1) for x, y in passes(((2, 1), (1, 2)), (1, 0), 5)]
    assert slanted == [0, 26.6, 38.7, 42.9, 44.3, 44.8]
    # the stocking
    assert 12 / 8 == 1.5 and 6.4 / 8 == .8
    x, y = go(STOCKING, (1, 1))
    assert (x, y) == (1.5, .8) and round(degrees(atan2(y, x))) == 28
    # the beans
    assert POTS == [[25, 30, 36, 43, 52, 62, 74], [25] * 7, [25, 20, 16, 13, 10, 8, 6]]
    assert [sum(p[k] for p in POTS) for k in (0, 6)] == [75, 105] and round(100 * 25 / 75) == 33 and round(100 * 74 / 105) == 70
    assert round(1.2 ** 25) == 95 and round(.8 / 1.2, 2) == .67
    # the puzzles
    assert go(((3, 0), (0, -2)), (1, 1)) == (3, -2)
    m = ((4, 1), (2, 3))
    assert (go(m, (1, 1)), go(m, (1, 0)), go(m, (1, -2))) == ((5, 5), (4, 2), (2, -4))
    assert 5 + 2 == 7 and 5 * 2 == 10
    assert 5 ** 2 == 25 and go(((5, 1), (0, 5)), (1, 0)) == (5, 0)
    assert go(m, go(m, go(m, (2, -1)))) == (133, 109) == (125 + 8, 125 - 16)
    turn = ((1, -1), (1, 1))
    assert passes(turn, (1, 0), 8)[-1] == (16, 0) and passes(turn, (1, 0), 4)[-1] == (-4, 0) and isclose(sqrt(2) ** 8, 16)
    a = [1, 3]
    while len(a) < 12:
        a.append(3 * a[-1] - 2 * a[-2])
    assert a[:6] == [1, 3, 7, 15, 31, 63] and all(b == 2 ** (k + 1) - 1 for k, b in enumerate(a))
    flat = ((1, 0), (0, 0))
    assert times(flat, flat) == flat and times(((.5, .5), (.5, .5)), ((.5, .5), (.5, .5))) == ((.5, .5), (.5, .5))
    # eigenvalues 2 and -3: A + 2I has 4 and -1
    n = ((2, 0), (0, -3))
    assert [n[0][0] + 2, n[1][1] + 2] == [4, -1]
    # the three squares
    assert passes(P, (800, 0, 0), 5) == [(800, 0, 0), (400, 400, 0), (200, 400, 200), (200, 300, 300), (250, 250, 300), (275, 250, 275)]
    assert go(P, (1, 1, 1)) == (1, 1, 1) and round(800 / 3) == 267
    print('ok')
