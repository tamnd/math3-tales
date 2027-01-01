"""The numbers of D11 8.4: a carpet of 3 by 2.5 metres in five pieces on a chessboard with squares of half a metre.

A piece is (x, y, w, h) in metres: the left upper corner, the width and the height. The square at the corner (0, 0) is black."""
from fractions import Fraction as F
from random import Random

HALF = F(1, 2)
CARPET = (F(0), F(0), F(3), F(5, 2))
PIECES = {'A': (F(0), F(0), F(2), HALF), 'B': (F(2), F(0), F(1), F(3, 2)), 'C': (HALF, F(3, 2), F(5, 2), F(1)),
          'D': (F(0), HALF, HALF, F(2)), 'E': (HALF, HALF, F(3, 2), F(1))}
WISH = (F(0), F(0), F(5, 2), F(5, 2))
STRIPS = [(F(0), F(0), F(2), F(5, 2)), (F(2), F(0), HALF, F(2))]
MILL = [(F(0), F(0), F(2), HALF), (F(2), F(0), HALF, F(2)), (HALF, F(2), F(2), HALF), (F(0), HALF, HALF, F(2))]
INSIDE = [(HALF, HALF, F(1), F(3, 2)), (F(3, 2), HALF, HALF, F(1))]
HOLES = [(F(2), F(2), HALF, HALF), (HALF, HALF, F(3, 2), F(3, 2)), (F(3, 2), F(3, 2), HALF, HALF)]
CORNER = (F(7, 10), F(6, 10))


def stretches(start, length):
    """A thread from start: its pieces (length, black?) between the half metre lines."""
    out, here, end = [], F(start), F(start) + length
    while here < end:
        k = here // HALF
        stop = min(end, (k + 1) * HALF)
        out.append((stop - here, k % 2 == 0))
        here = stop
    return out


def along(start, length):
    """Black and white length of a thread."""
    parts = stretches(start, length)
    return sum((a for a, b in parts if b), F(0)), sum((a for a, b in parts if not b), F(0))


def areas(piece):
    """Black and white area, added up over all small rectangles."""
    x, y, w, h = piece
    black = white = F(0)
    for a, p in stretches(x, w):
        for b, q in stretches(y, h):
            if p == q:
                black += a * b
            else:
                white += a * b
    return black, white


def whole(piece):
    return piece[2].denominator == 1 or piece[3].denominator == 1


def fills(pieces, big):
    """True if the pieces fill the big rectangle and no two lie on each other."""
    x, y, w, h = big
    inside = all(x <= p and y <= q and p + a <= x + w and q + b <= y + h for p, q, a, b in pieces)
    apart = all(p + a <= r or r + c <= p or q + b <= t or t + d <= q for i, (p, q, a, b) in enumerate(pieces) for r, t, c, d in pieces[:i])
    return inside and apart and sum(a * b for _, _, a, b in pieces) == w * h


if __name__ == '__main__':
    assert fills(list(PIECES.values()), CARPET) and all(whole(p) for p in PIECES.values())
    assert all((p[2].denominator == 1) != (p[3].denominator == 1) for p in PIECES.values())  # exactly one whole side each
    assert [p[2] * p[3] for p in PIECES.values()] == [1, F(3, 2), F(5, 2), 1, F(3, 2)] and CARPET[2] * CARPET[3] == F(15, 2)
    assert [areas(p) for p in PIECES.values()] == [(v, v) for v in (HALF, F(3, 4), F(5, 4), HALF, F(3, 4))] and areas(CARPET) == (F(15, 4), F(15, 4))
    # no cut goes from edge to edge
    assert all(any(p[0] < c < p[0] + p[2] for p in PIECES.values()) for c in (HALF, F(2)))
    assert all(any(p[1] < c < p[1] + p[3] for p in PIECES.values()) for c in (HALF, F(3, 2)))
    # a thread of one metre, and a piece with a whole side, at many places
    chance = Random(8)
    for _ in range(4000):
        x, y, h = (F(chance.randrange(0, 400), 60) for _ in range(3))
        n = chance.randrange(1, 4)
        assert along(x, n) == (F(n, 2), F(n, 2))
        for piece in ((x, y, F(n), h), (x, y, h, F(n))):
            assert areas(piece)[0] == areas(piece)[1]
    assert stretches(F(3, 10), 1) == [(F(1, 5), True), (HALF, False), (F(3, 10), True)]
    # the wish: 2.5 by 2.5
    assert areas(WISH) == (F(13, 4), F(3)) and WISH[2] * WISH[3] == F(25, 4)
    assert fills([*STRIPS, HOLES[0]], WISH) and fills([*MILL, HOLES[1]], WISH) and fills([*MILL, *INSIDE, HOLES[2]], WISH)
    assert all(whole(p) for p in STRIPS + MILL + INSIDE) and not any(whole(p) for p in HOLES)
    assert [a[0] - a[1] for a in map(areas, HOLES)] == [F(1, 4)] * 3 and [p[2] * p[3] for p in HOLES] == [F(1, 4), F(9, 4), F(1, 4)]
    # a corner of 0.7 by 0.6, and every corner below one metre
    a, b = CORNER
    assert along(0, a) == (HALF, F(1, 5)) and along(0, b) == (HALF, F(1, 10))
    assert areas((F(0), F(0), a, b)) == (F(27, 100), F(15, 100)) and F(3, 10) * F(4, 10) == F(12, 100)
    assert areas((F(0), F(0), 1 + a, 2 + b))[0] - areas((F(0), F(0), 1 + a, 2 + b))[1] == F(12, 100)
    for i in range(1, 60):
        for j in range(1, 60):
            black, white = areas((F(0), F(0), F(i, 20), F(j, 20)))
            (p, q), (r, s) = along(0, F(i, 20)), along(0, F(j, 20))
            assert black - white == (p - q) * (r - s) and (black == white) == (i % 20 == 0 or j % 20 == 0) and black >= white
    # the same rug at another place
    assert areas((F(1, 4), F(0), HALF, HALF)) == (F(1, 8), F(1, 8)) and areas((F(0), F(0), HALF, HALF)) == (F(1, 4), F(0))
    # think about it
    assert areas((F(0), F(0), F(7, 2), F(3, 2))) == (F(11, 4), F(5, 2))
    print('8.4: all sums are right')
