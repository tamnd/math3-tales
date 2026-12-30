"""The numbers of A1 4.6: two treaties, addresses, leaning streets and two loudspeakers. figs.py draws from them."""
from fractions import Fraction
from itertools import product

PICNIC = (2, 3)
HOUSE = (1, 2, 3)
WAYS = (((1, 2, 0), (0, 0, 3)), ((0, 2, 0), (1, 0, 3)))  # floor plus wall
LEAN = ((1, 0), (1, 1))
CORNER = (3, 1)
SOUND = (5, 1)                  # left, right


def add(u, v):
    return tuple(a + b for a, b in zip(u, v, strict=True))


def times(c, v):
    return tuple(c * a for a in v)


def split(v):
    """same and opposite"""
    s, d = Fraction(v[0] + v[1], 2), Fraction(v[0] - v[1], 2)
    return (s, s), (d, -d)


if __name__ == '__main__':
    small = range(-5, 6)
    assert add((2, 0), (0, 3)) == PICNIC and 0 not in PICNIC
    assert add((4, 0), (0, 3)) == (4, 3)
    # floor z = 0 and wall y = 0
    assert all(add(f, w) == HOUSE and f[2] == 0 and w[1] == 0 for f, w in WAYS)
    d = add(WAYS[1][0], times(-1, WAYS[0][0]))
    assert d == (-1, 0, 0) and add(WAYS[0][1], times(-1, d)) == WAYS[1][1]
    assert all(add((x, y, 0), (0, 0, z)) == (x, y, z) for x, y, z in product(small, repeat=3))
    # streets that lean: b = y and a = x - y, and only one way
    assert add(times(2, LEAN[0]), times(1, LEAN[1])) == CORNER
    for x, y in product(small, repeat=2):
        ways = [(a, b) for a, b in product(range(-12, 13), repeat=2) if add(times(a, LEAN[0]), times(b, LEAN[1])) == (x, y)]
        assert ways == [(x - y, y)]
    # three streets
    assert add((1, 0), (0, 1)) == (1, 1)
    # loudspeakers
    assert split(SOUND) == ((3, 3), (2, -2)) and add(*split(SOUND)) == SOUND
    assert split((4, 4)) == ((4, 4), (0, 0)) and split((0, 6)) == ((3, 3), (-3, 3))
    # think about it: symmetric plus skew
    m, s, k = ((1, 4), (2, 3)), ((1, 3), (3, 3)), ((0, 1), (-1, 0))
    assert all(m[i][j] == s[i][j] + k[i][j] and s[i][j] == s[j][i] and k[i][j] == -k[j][i] for i in (0, 1) for j in (0, 1))
    # x + y + z = 0 and x = y share the line of (1, 1, -2)
    assert [v for v in product(small, repeat=3) if sum(v) == 0 and v[0] == v[1]] == [(t, t, -2 * t) for t in (-2, -1, 0, 1, 2)]
    print('ok')
