"""The numbers of T1 9.2: right corners, the list of frames, the circle and the tree."""
from fractions import Fraction
from math import acos, degrees, gcd, isqrt

FIRST = [(3, 4, 5), (5, 12, 13), (15, 8, 17), (7, 24, 25), (21, 20, 29)]


def frame(m, n):
    return m * m - n * n, 2 * m * n, m * m + n * n


def good(m, n):
    return m > n > 0 and gcd(m, n) == 1 and (m - n) % 2 == 1


def halves(f):
    a, _, c = f
    return Fraction(c + a, 2), Fraction(c - a, 2)


def point(t):
    return (1 - t * t) / (1 + t * t), 2 * t / (1 + t * t)


def children(f):
    a, b, c = f
    return [(a - 2 * b + 2 * c, 2 * a - b + 2 * c, 2 * a - 2 * b + 3 * c), (a + 2 * b + 2 * c, 2 * a + b + 2 * c, 2 * a + 2 * b + 3 * c),
            (-a + 2 * b + 2 * c, -2 * a + b + 2 * c, -2 * a + 2 * b + 3 * c)]


def parent(f):
    a, b, c = f
    return abs(a + 2 * b - 2 * c), abs(2 * a + b - 2 * c), 3 * c - 2 * a - 2 * b


def primitive(top):
    """All primitive triples with the first leg odd and the longest side up to top, by trying all legs."""
    out = []
    for c in range(1, top + 1):
        for a in range(1, c, 2):
            b = isqrt(c * c - a * a)
            if b and b * b == c * c - a * a and gcd(a, b) == 1:
                out.append((a, b, c))
    return out


if __name__ == '__main__':
    assert 3**2 + 4**2 == 25 == 5**2 and 4**2 + 5**2 == 41 and 6**2 == 36 and round(degrees(acos(Fraction(5, 40)))) == 83
    assert [frame(*p) for p in ((2, 1), (3, 2), (4, 1), (4, 3), (5, 2))] == FIRST and frame(3, 1) == (8, 6, 10) and frame(4, 2) == (12, 16, 20)
    assert [halves(f) for f in FIRST] == [(4, 1), (9, 4), (16, 1), (16, 9), (25, 4)] and halves((6, 8, 10)) == (8, 2)
    assert halves((9, 12, 15)) == (12, 3) and frame(125, 54) == (12709, 13500, 18541) and good(125, 54)
    assert sorted(primitive(200)) == sorted(frame(m, n) for m in range(1, 15) for n in range(1, m) if good(m, n) and m * m + n * n <= 200)
    assert sorted(f for f in primitive(49) if max(f[:2]) <= 24) == sorted(FIRST)
    assert len(primitive(49)) == 7 and all(b % 4 == 0 and c % 2 for _, b, c in primitive(200))
    F = Fraction
    assert point(F(1, 2)) == (F(3, 5), F(4, 5)) and point(F(2, 3)) == (F(5, 13), F(12, 13)) and point(F(1, 4)) == (F(15, 17), F(8, 17))
    assert all(point(F(n, m)) == (F(frame(m, n)[0], frame(m, n)[2]), F(frame(m, n)[1], frame(m, n)[2])) for m in range(2, 20) for n in range(1, m))
    assert children((3, 4, 5)) == [(5, 12, 13), (21, 20, 29), (15, 8, 17)] and all(parent(k) == (3, 4, 5) for k in children((3, 4, 5)))
    seen, row = {(3, 4, 5)}, [(3, 4, 5)]
    while row:
        row = [k for f in row for k in children(f) if k[2] <= 2000]
        assert not seen & set(row)
        seen |= set(row)
    assert seen == set(primitive(2000))
    assert all(parent(f) in seen and parent(f)[2] < f[2] for f in seen - {(3, 4, 5)})
    assert parent((21, 20, 29)) == (3, 4, 5) and 3 * 29 - 2 * 21 - 2 * 20 == 5
    assert sum((8, 15, 17)) == 40 and sum((5, 12, 13)) == 30 and [f for f in primitive(200) if 9 in f] == [(9, 40, 41)] and frame(5, 4) == (9, 40, 41)
    assert frame(5, 3) == (16, 30, 34) and [m * (m + n) for m in range(1, 7) for n in range(1, m) if m * (m + n) == 20] == [20] and frame(4, 1) == (15, 8, 17)
    print('ok')
