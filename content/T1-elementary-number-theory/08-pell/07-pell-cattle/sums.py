"""The numbers of T1 8.7, the cattle of the Sun. The whole answer is calculated here."""
import sys
from fractions import Fraction as F
from math import isqrt


def seed(d):
    """The number of floors up to the least answer of x*x - d*y*y = 1, and the answer itself."""
    r, m, q = isqrt(d), 0, 1
    a, old, now, n = r, (1, 0), (r, 1), 1
    while now[0] ** 2 - d * now[1] ** 2 != 1:
        m = a * q - m
        q = (d - m * m) // q
        a = (r + m) // q
        old, now, n = now, (a * now[0] + old[0], a * now[1] + old[1]), n + 1
    return n, now


def times(d, a, b):
    return a[0] * b[0] + d * a[1] * b[1], a[0] * b[1] + a[1] * b[0]


def period(d):
    """The length of the round of the tower, without the large fractions."""
    r, m, q = isqrt(d), 0, 1
    a, n = r, 0
    while True:
        m = a * q - m
        q = (d - m * m) // q
        a, n = (r + m) // q, n + 1
        if q == 1:
            return n


SMALL_BULLS = (2226, 1602, 1580, 891)
BULLS = tuple(4657 * b for b in SMALL_BULLS)
COWS = (7206360, 4893246, 3515820, 5439213)
TOTAL = sum(BULLS) + sum(COWS)
GAP = 3 * 11 * 29 * 4657
D = 8 * (BULLS[2] + BULLS[3]) * GAP
D0 = 4729494


def digits(d):
    n, (x, _) = seed(d)
    return n, len(str(x))


DOTS = {d: digits(d) for d in range(2, 501) if isqrt(d) ** 2 != d}
FIFTY = [(3, 2), (17, 12), (99, 70)]
RING = [(3, 2), (2, 2), (4, 0), (2, 3), (3, 3), (1, 0)]

if __name__ == '__main__':
    sys.set_int_max_str_digits(0)
    w, x, y, z = SMALL_BULLS
    assert (w, x, y) == (F(5, 6) * x + z, F(9, 20) * y + z, F(13, 42) * w + z)
    assert (F(5, 6) * x, F(9, 20) * y, F(13, 42) * w) == (1335, 711, 689)
    assert (F(1, 2) + F(1, 3), F(1, 4) + F(1, 5), F(1, 6) + F(1, 7)) == (F(5, 6), F(9, 20), F(13, 42))
    assert BULLS == (10366482, 7460514, 7358060, 4149387)
    # the three rules for the bulls put into each other, and the round of the cows
    assert F(5, 6) * F(9, 20) * F(13, 42) == F(13, 112) and (F(5, 6) * F(9, 20) + F(5, 6) + 1) / (1 - F(13, 112)) == F(742, 297)
    assert (F(13, 42) * 742 + 297).denominator == 3 and (3 * 742, 3 * 297) == (w, z)
    assert F(7, 12) * F(9, 20) * F(11, 30) * F(13, 42) == F(143, 4800) and 4800 - 143 == 4657
    W, X, Y, Z = BULLS
    a, b, c, e = COWS
    assert (a, b, c, e) == (F(7, 12) * (X + b), F(9, 20) * (Y + c), F(11, 30) * (Z + e), F(13, 42) * (W + a))
    # with 2226 white bulls the cows are fractions with the denominator 4657
    assert {F(v, 4657).denominator for v in COWS} == {4657} and all(4657 % p for p in range(2, 69))
    assert round(a / 4657, 2) == 1547.43
    assert TOTAL == 50389082 and sum(BULLS) == 29334443 and sum(COWS) == 21054639
    assert W + X == 17826996 == 4 * GAP and GAP == 4456749 and Y + Z == 11507447
    assert D == 410286423278424 == D0 * 9314**2
    assert TOTAL // 86400 == 583 and D % 29 == 0 and D % 29**2 and 8 + 2 * 206545 / 3600 - 24 * 5 > 2.7
    assert seed(D0)[0] == 92 and period(D) == 203254
    u = seed(D0)[1]
    assert [len(str(v)) for v in u] == [45, 41]
    # the first power of u whose second side is a multiple of 9314
    p, n = tuple(v % 9314 for v in u), 1
    q = p
    while q[1]:
        q, n = tuple(v % 9314 for v in times(D0, q, p)), n + 1
    assert n == 2329
    r, base, k = (1, 0), u, n
    while k:
        if k & 1:
            r = times(D0, r, base)
        base, k = times(D0, base, base), k >> 1
    h, t = r[0], r[1] // 9314
    assert h * h - D * t * t == 1
    herd = str(TOTAL * GAP * t * t)
    assert len(str(h)) == 103273 and len(herd) == 206545 and herd[:8] == '77602714' and herd[-8:] == '55081800'
    assert isqrt((W + X) * GAP * t * t) ** 2 == (W + X) * GAP * t * t
    assert isqrt(8 * (Y + Z) * GAP * t * t + 1) == h
    assert len(str(isqrt(TOTAL * GAP * t * t))) == 103273
    assert divmod(206545, 3600)[0] == 57 and divmod(2 * 206545, 3600)[0] == 114 and 206545 % 3600 // 60 == 22
    assert [DOTS[d] for d in (7, 13, 61, 109, 313)] == [(4, 1), (10, 3), (22, 10), (30, 15), (34, 17)]
    assert seed(60)[1] == (31, 4) and seed(62)[1] == (63, 8)
    assert all(a * a - 2 * b * b == 1 for a, b in FIFTY) and times(2, FIFTY[1], FIFTY[0]) == FIFTY[2] and seed(50)[1] == (99, 14)
    p, ring = (1, 0), []
    for _ in range(6):
        p = tuple(v % 5 for v in times(2, p, (3, 2)))
        ring.append(p)
    assert ring == RING
    assert 13.8e9 * 9.46e15 < 1e27 and 13.8e9 * 9.46e15 > 1e26
    m = [n / k for k, n in DOTS.values() if k > 20]
    print('sums of 8.7 agree', min(m), max(m), sum(m) / len(m), max(DOTS.values()), len(str(D)))
