"""Every number and every claim of F1 8.4 that a reader can check."""
from math import gcd, isqrt

LEFT, RIGHT, ROWS, GOOD = 252, 198, 8, 200


def rods(n): return [d for d in range(1, n+1) if n % d == 0]


def cuts(a, b):
    """The pairs of cords, each time the short one is cut off the long one, until both are equal."""
    out = [(a, b)]
    while a != b:
        if a > b: a -= b
        else: b -= a
        out.append((a, b))
    return out


def table(a, b):
    """Euclid's algorithm with divisions: rows (a, q, b, r)."""
    out = []
    while b: out.append((a, a//b, b, a % b)); a, b = b, a % b
    return out


def fewest(a, b):
    """How many cuts are needed until one of the cords is the rod itself."""
    return next(k for k, p in enumerate(cuts(a, b)) if min(p) == gcd(a, b))


if __name__ == '__main__':
    assert 42*6 == LEFT and 33*6 == RIGHT
    a, b = rods(LEFT), rods(RIGHT)
    assert a == [1, 2, 3, 4, 6, 7, 9, 12, 14, 18, 21, 28, 36, 42, 63, 84, 126, 252] and b == [1, 2, 3, 6, 9, 11, 18, 22, 33, 66, 99, 198]
    assert len(a) == 18 and len(b) == 12 and [d for d in a if d in b] == [1, 2, 3, 6, 9, 18]
    assert cuts(LEFT, RIGHT) == [(252, 198), (54, 198), (54, 144), (54, 90), (54, 36), (18, 36), (18, 18)]
    for p in cuts(LEFT, RIGHT): assert [d for d in rods(p[0]) if p[1] % d == 0] == rods(18)
    assert table(LEFT, RIGHT) == [(252, 1, 198, 54), (198, 3, 54, 36), (54, 1, 36, 18), (36, 2, 18, 0)]
    # the wall
    assert LEFT//18 == 14 and RIGHT//18 == 11 and (14+11)*ROWS == GOOD and (LEFT+RIGHT)//6*ROWS == 600 and (LEFT+RIGHT)//9*ROWS == 400
    # every pair: the last cord is the greatest common divisor, and two divisions halve the first number
    for m in range(1, 90):
        for n in range(1, 90): assert cuts(m, n)[-1] == (gcd(m, n),)*2 and (m < n or 2*(m % n) < m)
    # the sheet of paper, 297 by 210
    assert [(q, y) for _, q, y, _ in table(297, 210)] == [(1, 210), (2, 87), (2, 36), (2, 15), (2, 6), (2, 3)] and gcd(297, 210) == 3
    # puzzles
    assert gcd(30, 12) == 6 and 30*12//36 == 10
    assert all(gcd(n, n+1) == 1 and gcd(n, n+2) == (1 if n % 2 else 2) for n in range(1, 500))
    assert [min(p) for p in cuts(21, 13)] == [13, 8, 5, 3, 2, 1, 1] and [q for _, q, _, _ in table(21, 13)] == [1, 1, 1, 1, 1, 2]
    assert table(200, 8) == [(200, 25, 8, 0)]
    # the play
    assert [(gcd(m, n), fewest(m, n)) for m, n in ((30, 12), (85, 51), (252, 198), (200, 8), (21, 13))] == [(6, 2), (17, 2), (18, 5), (8, 0), (1, 5)]
    # the drum: three strokes on eight beats, x..x..x. has the gaps 3, 3, 2; five strokes have 2, 1, 2, 1, 2
    gaps = lambda s: [len(p)+1 for p in s.split('x')[1:]]
    assert gaps('x..x..x.') == [3, 3, 2] and gaps('x.xx.xx.') == [2, 1, 2, 1, 2]
    # the side of a square and its diagonal: no common rod, twice q*q is never r*r
    assert not any(isqrt(2*q*q)**2 == 2*q*q for q in range(1, 5000))
