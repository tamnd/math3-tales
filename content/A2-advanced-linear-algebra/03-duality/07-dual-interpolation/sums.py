"""The numbers of A2 3.7: three lamps, the curve between them, and the area of the wall from three heights."""
from fractions import Fraction as Q

LAMPS = (0, 1, 2)
HEIGHTS = (1, 2, 5)
WALL = (1, 0, 1)                                 # 1 + x^2, coefficients from the lowest power up
FLAT = (0, 2, -3, 1)                             # x (x - 1) (x - 2)
TIMES4 = (0, 0, 0, 0, 1)                         # x^4


def value(p, x):
    return sum(c * x ** k for k, c in enumerate(p))


def times(p, q):
    out = [Q(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i + j] += a * b
    return tuple(out)


def plus(p, q, c=1):
    n = max(len(p), len(q))
    p, q = (*p, *[0] * (n - len(p))), (*q, *[0] * (n - len(q)))
    return tuple(a + c * b for a, b in zip(p, q, strict=True))


def own(places):
    """For each place the curve that is 1 there and 0 at the other places."""
    curves = []
    for i, t in enumerate(places):
        p = (Q(1),)
        for k, u in enumerate(places):
            if k != i:
                p = times(p, (Q(-u) / (t - u), Q(1) / (t - u)))
        curves.append(p)
    return curves


def area(p, a=0, b=2):
    return sum(Q(c) * (Q(b) ** (k + 1) - Q(a) ** (k + 1)) / (k + 1) for k, c in enumerate(p))


def weights(places, a=0, b=2):
    return [area(p, a, b) for p in own(places)]


def rule(p, a=0, b=2):
    """Simpson's rule on the piece from a to b."""
    return Q(b - a) / 6 * (value(p, Q(a)) + 4 * value(p, Q(a + b) / 2) + value(p, Q(b)))


OWN = own(LAMPS)
WEIGHTS = weights(LAMPS)
NINE = weights([Q(k, 4) for k in range(9)])

if __name__ == '__main__':
    assert OWN == [(1, Q(-3, 2), Q(1, 2)), (0, 2, -1), (0, Q(-1, 2), Q(1, 2))]
    assert [[value(p, t) for t in LAMPS] for p in OWN] == [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
    total = (0,)
    for h, p in zip(HEIGHTS, OWN, strict=True):
        total = plus(total, p, h)
    assert total == WALL and tuple(value(WALL, t) for t in LAMPS) == HEIGHTS and value(WALL, Q(3, 2)) == Q(13, 4)
    # the fourth lamp
    assert [value(p, 3) for p in OWN] == [1, -3, 3] and 1 - 3 * 2 + 3 * 5 == 10 == value(WALL, 3)
    # the paint
    assert WEIGHTS == [Q(1, 3), Q(4, 3), Q(1, 3)]
    assert sum(w * h for w, h in zip(WEIGHTS, HEIGHTS, strict=True)) == Q(14, 3) == area(WALL)
    assert sum(Q(2, 3) * h for h in HEIGHTS) == Q(16, 3) and Q(2, 21) < Q(1, 10)
    # the curve that is 0 under each lamp
    assert times(times((0, 1), (-1, 1)), (-2, 1)) == FLAT and [value(FLAT, t) for t in LAMPS] == [0, 0, 0] and area(FLAT) == 0
    assert area(FLAT, 0, 1) == Q(1, 4) == -area(FLAT, 1, 2)
    assert all(value(FLAT, 1 - s) == -value(FLAT, 1 + s) for s in (Q(1, 4), Q(1, 2), Q(1)))
    for a in range(-2, 3):
        for b in range(-2, 3):
            assert rule((a, b, 3, a - b)) == area((a, b, 3, a - b))
    # degree 4 fails; two short pieces are better
    assert rule(TIMES4) == Q(20, 3) and area(TIMES4) == Q(32, 5)
    two = rule(TIMES4, 0, 1) + rule(TIMES4, 1, 2)
    assert two == Q(77, 12) and Q(20, 3) - Q(32, 5) == Q(4, 15) == 16 * (two - Q(32, 5))
    # nine lamps: negative amounts for the first time
    for n in range(1, 9):
        w = weights([Q(2 * k, n) for k in range(n + 1)])
        assert sum(w) == 2 and (min(w) < 0) == (n == 8)
    assert [i for i, w in enumerate(NINE) if w < 0] == [2, 4, 6] and [round(float(w), 2) for w in NINE] == [.07, .42, -.07, .74, -.32, .74, -.07, .42, .07]
    many = weights([Q(k, 10) for k in range(21)])
    assert round(float(max(many))) == 166 and round(float(min(many))) == -180
    # the questions: lamps at 0 and 1; the area from 0 to 1 by two lamps; the clock with five hours
    assert plus(times((3,), (1, -1)), times((8,), (0, 1))) == (3, 5) and weights((0, 1), 0, 1) == [Q(1, 2), Q(1, 2)]
    lines = [(a, b) for a in range(5) for b in range(5) if (a + b) % 5 == 4 and (a + 2 * b) % 5 == 2]
    assert lines == [(1, 3)] and (2 * 4 - 2) % 5 == 1
    print('ok')
