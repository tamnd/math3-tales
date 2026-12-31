"""The numbers of F1 10.3. The walk and the tree are tested on many tiles, and a test is not a proof."""
from fractions import Fraction
from math import gcd


def before(d):
    """T(d): the number of tiles in the slanting rows before row d, 0 + 1 + ... + d."""
    return d * (d + 1) // 2


def tile(m, n):
    """The place of the pair (m, n) on the walk."""
    return before(m + n) + n


def pair(p):
    """The way back: the pair on tile p."""
    d = 0
    while before(d + 1) <= p:
        d += 1
    n = p - before(d)
    return d - n, n


def fraction(p):
    """The top and the bottom of the fraction on tile p. The tile (m, n) holds (m + 1)/(n + 1)."""
    m, n = pair(p)
    return m + 1, n + 1


def tile_of(top, bottom):
    return tile(top - 1, bottom - 1)


def queue(k):
    """The first k fractions of the walk without the repeats."""
    out, p = [], 0
    while len(out) < k:
        a, b = fraction(p)
        if gcd(a, b) == 1:
            out.append((a, b))
        p += 1
    return out


def children(a, b):
    return (a, a + b), (a + b, b)


def parent(a, b):
    return (a, b - a) if a < b else (a - b, b)


def family(a, b):
    """The fractions from a/b up to 1/1."""
    out = [(a, b)]
    while (a, b) != (1, 1):
        a, b = parent(a, b)
        out.append((a, b))
    return out


FIRST = queue(11)
LEVELS = [[(1, 1)]]
for _ in range(3):
    LEVELS.append([c for f in LEVELS[-1] for c in children(*f)])

if __name__ == '__main__':
    assert [before(d) for d in range(8)] == [0, 1, 3, 6, 10, 15, 21, 28]
    assert all(tile(*pair(p)) == p for p in range(3000)) and all(pair(tile(m, n)) == (m, n) for m in range(50) for n in range(50))
    assert [fraction(p) for p in range(10)] == [(1, 1), (2, 1), (1, 2), (3, 1), (2, 2), (1, 3), (4, 1), (3, 2), (2, 3), (1, 4)]
    assert FIRST == [(1, 1), (2, 1), (1, 2), (3, 1), (1, 3), (4, 1), (3, 2), (2, 3), (1, 4), (5, 1), (1, 5)]
    assert tile_of(4, 5) == 32 == 28 + 4 and before(7) == 28
    assert [fraction(p) for p in range(28, 33)] == [(8, 1), (7, 2), (6, 3), (5, 4), (4, 5)]
    # tile 100
    assert before(13) == 91 and before(14) == 105 and pair(100) == (4, 9) and fraction(100) == (5, 10)
    assert Fraction(5, 10) == Fraction(1, 2) and FIRST[2] == (1, 2)
    # between two fractions
    assert Fraction(1, 2) < Fraction(3, 5) < Fraction(2, 3) and Fraction(1, 2) < Fraction(4, 7) < Fraction(3, 5)
    assert (Fraction(1, 2) + Fraction(2, 3)) / 2 == Fraction(7, 12)
    assert Fraction(3, 1000) / 2 == Fraction(3, 2000)
    # the family tree
    assert family(5, 7) == [(5, 7), (5, 2), (3, 2), (1, 2), (1, 1)]
    assert LEVELS[2] == [(1, 3), (3, 2), (2, 3), (3, 1)] and LEVELS[3] == [(1, 4), (4, 3), (3, 5), (5, 2), (2, 5), (5, 3), (3, 4), (4, 1)]
    row, seen = [(1, 1)], set()
    for _ in range(12):
        assert all(gcd(a, b) == 1 for a, b in row) and not seen & set(row) and len(set(row)) == len(row)
        seen |= set(row)
        row = [c for f in row for c in children(*f)]
    assert all((a, b) in seen for a in range(1, 13) for b in range(1, 13) if gcd(a, b) == 1 and a + b <= 13)
    # exercises
    assert tile(2, 5) == 33 and tile_of(3, 6) == tile(2, 5) and pair(20) == (0, 5) and fraction(20) == (1, 6)
    assert family(4, 7) == [(4, 7), (4, 3), (1, 3), (1, 2), (1, 1)]
    print('ok')
