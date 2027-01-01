"""The numbers of the workshop of A2 Chapter 7: fourteen knocks, two walks in a muffin tin, a messed up table and nine puzzles."""
from itertools import product
from math import gcd

WITH_3, ALL_2 = ((2, 1, 0), (0, 2, 0), (0, 0, 3)), ((2, 1, 0), (0, 2, 0), (0, 0, 2))
KNOCKS = [v for v in product((0, 1), repeat=3) if any(v)]
MESS = [('', ((2, 0), (0, 6))), ('r1+r2', ((2, 6), (0, 6))), ('c1+c2', ((8, 6), (6, 6))), ('r2+2r1', ((8, 6), (22, 18)))]


def use(m, v):
    return tuple(sum(a * b for a, b in zip(row, v, strict=True)) for row in m)


def mul(m, n):
    return tuple(zip(*(use(m, c) for c in zip(*n, strict=True)), strict=True))


def beats(m, v, n):
    out = [v]
    for _k in range(n):
        out.append(use(m, out[-1]))
    return out


def rank(rows):
    rows, r = [list(row) for row in rows], 0
    for c in range(len(rows[0])):
        p = next((i for i in range(r, len(rows)) if rows[i][c]), None)
        if p is None:
            continue
        rows[r], rows[p] = rows[p], rows[r]
        for i in range(r + 1, len(rows)):
            rows[i] = [rows[r][c] * a - rows[i][c] * b for a, b in zip(rows[i], rows[r], strict=True)]
        r += 1
    return r


def room(m, v):
    return rank(beats(m, v, 2))


def walk(down, across):
    """The cups that a walk visits: one down and one to the right at each step, round the edge, until it is back."""
    places, at = [], (0, 0)
    while at not in places:
        places.append(at)
        at = (at[0] + 1) % down, (at[1] + 1) % across
    return places


def det(m):
    return m[0][0] * m[1][1] - m[0][1] * m[1][0]


def pmul(p, q):
    """Polynomials as lists, the constant first."""
    out = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i + j] += a * b
    return out


def tidy(m):
    """The list of a 2 by 2 table of whole numbers, from the divisor and the determinant."""
    g = gcd(*m[0], *m[1])
    return g, abs(det(m)) // g


if __name__ == '__main__':
    # the play
    assert {v: room(WITH_3, v) for v in KNOCKS} == {(1, 0, 0): 1, (0, 0, 1): 1, (0, 1, 0): 2, (1, 1, 0): 2, (1, 0, 1): 2, (0, 1, 1): 3, (1, 1, 1): 3}
    assert {v: room(ALL_2, v) for v in KNOCKS} == {(1, 0, 0): 1, (0, 0, 1): 1, (1, 0, 1): 1, (0, 1, 0): 2, (1, 1, 0): 2, (0, 1, 1): 2, (1, 1, 1): 2}
    assert all(room(m, v) == rank(beats(m, v, 6)) for m in (WITH_3, ALL_2) for v in KNOCKS)
    assert all(room(ALL_2, v) <= 2 for v in product(range(-4, 5), repeat=3) if any(v))
    assert all((room(WITH_3, v) == 3) == (v[1] != 0 and v[2] != 0) for v in product(range(-4, 5), repeat=3) if any(v))
    assert beats(WITH_3, (0, 1, 1), 2) == [(0, 1, 1), (1, 2, 3), (4, 4, 9)] and beats(ALL_2, (0, 1, 1), 2) == [(0, 1, 1), (1, 2, 2), (4, 4, 4)]
    assert beats(ALL_2, (1, 1, 1), 2) == [(1, 1, 1), (3, 2, 2), (8, 4, 4)]
    assert all(c == 4 * b - 4 * a for v in KNOCKS for a, b, c in zip(*beats(ALL_2, v, 2), strict=True))
    # the tin
    assert len(walk(3, 4)) == 12 and len(set(walk(3, 4))) == 12 and len(walk(2, 4)) == 4
    assert tidy(((3, 0), (0, 4))) == (1, 12) and tidy(((2, 0), (0, 4))) == (2, 4)
    assert tidy(((4, 0), (0, 6))) == (2, 12) and len(walk(4, 6)) == 12
    for r, c in product(range(4), range(6)):  # no step is longer than 12 in the tin with 4 rows of 6
        assert (12 * r % 4, 12 * c % 6) == (0, 0)
    for r, c in product(range(2), range(4)):  # any equal steps in the small tin are back after four at the latest
        assert (4 * r % 2, 4 * c % 4) == (0, 0)
    # the messed up table
    assert all(tidy(m) == (2, 6) for _, m in MESS) and det(MESS[-1][1]) == 144 - 132 == 12
    # puzzle 1
    turn = ((0, -1), (1, 0))
    assert use(turn, (1, 0)) == (0, 1)
    # puzzle 2
    cube = pmul(pmul([-1, 1], [-1, 1]), [-1, 1])
    assert cube == [-1, 3, -3, 1]
    plate = ((0, 0, 1), (1, 0, -3), (0, 1, 3))
    assert beats(plate, (1, 0, 0), 3) == [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, -3, 3)]
    # puzzle 3
    ring = ((0, 0, 1), (1, 0, 0), (0, 1, 0))
    assert beats(ring, (1, 0, 0), 3) == [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 0, 0)] and use(ring, (1, 1, 1)) == (1, 1, 1)
    # puzzle 4
    plates = {'P': ((1, 1), (0, 1)), 'Q': ((1, 0), (0, 1)), 'R': ((2, 1), (-1, 0)), 'S': ((0, -1), (1, 2))}
    assert all((m[0][0] + m[1][1], det(m)) == (2, 1) for m in plates.values())
    assert mul(((1, 0), (-1, 1)), plates['P']) == mul(plates['R'], ((1, 0), (-1, 1)))
    assert mul(((-1, 0), (1, 1)), plates['P']) == mul(plates['S'], ((-1, 0), (1, 1)))
    # puzzle 5
    one, two = [1, 1], [-2, 1]
    label = [one, pmul(one, two), pmul(pmul(one, two), two)]
    assert [len(p) - 1 for p in label] == [1, 2, 3] and len(pmul(pmul(label[0], label[1]), label[2])) - 1 == 6
    # puzzle 6: after the two moves the table has x and x^5 - x^4, and the determinant x^6 - x^5 stays
    for x in range(-5, 6):
        assert x * x**5 - x**2 * x**3 == x * (x**5 - x**4) == x**6 - x**5
        assert x**5 - x**2 * x**2 == x**5 - x**4
    # puzzle 7: labels for a product of powers; for each kind one way to write the exponent as a sum
    ways = {2: [(2,), (1, 1)]}
    assert len(ways[2]) == 2 and len(list(product(ways[2], ways[2]))) == 4
    # puzzle 9: all plates of nine numbers from a home with 0 and 1, sorted by machine
    grid = [tuple(tuple(r) for r in (c[:3], c[3:6], c[6:])) for c in product((0, 1), repeat=9)]
    odd = lambda m: tuple(tuple(a % 2 for a in r) for r in m)  # noqa: E731

    def det3(m):
        (a, b, c), (d, e, f), (g, h, i) = m
        return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)

    keys = [s for s in grid if det3(s) % 2]
    assert len(keys) == 168
    left, classes = set(grid), 0
    back = {s: next(r for r in keys if odd(mul(s, r)) == ((1, 0, 0), (0, 1, 0), (0, 0, 1))) for s in keys}
    while left:
        a = min(left)
        left -= {odd(mul(mul(s, a), back[s])) for s in keys}
        classes += 1
    assert classes == 14 == 8 + 4 + 2
    print('ok')
