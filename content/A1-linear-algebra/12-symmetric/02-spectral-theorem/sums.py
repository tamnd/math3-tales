"""The numbers of A1 12.2: two tunes in one muddle, the three steps, a ring of three teapots, and the sum of two shadows."""
from math import acos, cos, degrees, hypot, isclose, sqrt

K = [[2, -1], [-1, 2]]
B = [[2, 1], [0, 1]]  # its lines cross at 45 degrees
RING = [[3, -1, -1], [-1, 3, -1], [-1, -1, 3]]  # three teapots in a ring, each with a spring of its own as well
START = (1, 0)
X = (3, 1)
P1 = [[.5, .5], [.5, .5]]  # the shadow on the line of (1, 1)
P2 = [[.5, -.5], [-.5, .5]]  # the shadow on the line of (1, -1)
Q = [[1 / sqrt(2), 1 / sqrt(2)], [1 / sqrt(2), -1 / sqrt(2)]]


def times(m, v):
    return tuple(sum(a * b for a, b in zip(row, v, strict=True)) for row in m)


def product(m, n):
    return [[sum(a * b for a, b in zip(row, col, strict=True)) for col in zip(*n, strict=True)] for row in m]


def dot(a, b):
    return sum(p * q for p, q in zip(a, b, strict=True))


def shadow(x, v):
    """The shadow of x on the line of v."""
    k = dot(x, v) / dot(v, v)
    return tuple(k * c for c in v)


def tunes(t):
    """The slow tune and the quick tune, for the start (1, 0)."""
    return cos(t) / 2, cos(sqrt(3) * t) / 2


def places(t):
    slow, quick = tunes(t)
    return slow + quick, slow - quick


def close(a, b):
    return all(isclose(p, q, abs_tol=1e-9) for r, s in zip(a, b, strict=True) for p, q in zip(r, s, strict=True))


if __name__ == '__main__':
    # the teapots really move like this: the push of the springs is minus K times the place
    h = 1e-4
    for t in (.3, 1.7, 5.2):
        before, now, after = places(t - h), places(t), places(t + h)
        bend = [(a - 2 * b + c) / h ** 2 for a, b, c in zip(before, now, after, strict=True)]
        assert all(abs(p + q) < 1e-5 for p, q in zip(bend, times(K, now), strict=True))
    assert places(0) == START and round(sqrt(3), 2) == 1.73
    # the shadows, the stretch and the sum
    assert shadow(X, (1, 1)) == (2, 2) and shadow(X, (1, -1)) == (1, -1)
    assert times(K, (2, 2)) == (2, 2) and times(K, (1, -1)) == (3, -3) and times(K, X) == (5, -1)
    # shadows on slanted lines count something twice
    assert shadow(X, (1, 0)) == (3, 0) and shadow(X, (1, -1)) == (1, -1)
    # the three steps
    lam, qt = [[1, 0], [0, 3]], [list(r) for r in zip(*Q, strict=True)]
    assert close(product(product(Q, lam), qt), K) and close(product(qt, Q), [[1, 0], [0, 1]])
    lengths = times(qt, X)
    assert [round(v, 2) for v in lengths] == [2.83, 1.41] and [round(v, 2) for v in times(lam, lengths)] == [2.83, 4.24]
    # the ring
    assert times(RING, (1, 1, 1)) == (1, 1, 1)
    for v in ((1, -1, 0), (1, 0, -1), (1, 1, -2), (2, -1, -1)):
        assert times(RING, v) == tuple(4 * c for c in v) and sum(v) == 0
    assert dot((1, -1, 0), (1, 0, -1)) == 1 and round(degrees(acos(1 / hypot(1, 1) ** 2))) == 60
    assert dot((1, -1, 0), (1, 1, -2)) == 0
    # the sum of two shadows
    assert [[1 * a + 3 * b for a, b in zip(r, s, strict=True)] for r, s in zip(P1, P2, strict=True)] == K
    assert product(P1, P1) == P1 and product(P2, P2) == P2 and product(P1, P2) == [[0, 0], [0, 0]]
    power = [[1, 0], [0, 1]]
    for _ in range(10):
        power = product(power, K)
    assert 1 / 2 + 59049 / 2 == 29525 and 1 / 2 - 59049 / 2 == -29524
    assert power == [[29525, -29524], [-29524, 29525]] and 3 ** 10 == 59049 and (59049 + 1) / 2 == 29525
    # think about it
    assert shadow((4, 2), (1, 1)) == (3, 3) and shadow((4, 2), (1, -1)) == (1, -1) and times(K, (4, 2)) == (6, 0)
    print('ok')
