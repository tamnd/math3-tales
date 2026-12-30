"""The numbers of T1 7.5: the scarves of the roots."""
from decimal import Decimal, getcontext
from fractions import Fraction
from math import isqrt, sqrt


def walk(d, n):
    """The first n visitors of the tower of the root of d: (P, Q, floor)."""
    p, q, out = 0, 1, []
    for _ in range(n):
        a = (p + isqrt(d)) // q
        out.append((p, q, a))
        p = a * q - p
        assert (d - p * p) % q == 0
        q = (d - p * p) // q
    return out


def pattern(d):
    """The roof and the repeating floors of the root of d."""
    seen, out = walk(d, 2 * d + 3), []
    for _, q, a in seen[1:]:
        out.append(a)
        if q == 1:
            return seen[0][2], out
    raise ValueError(d)


def chairs(d):
    """All pairs (P, Q) with 0 < P < root, root - P < Q < root + P, Q divides d - P^2."""
    r = isqrt(d)
    return [(p, q) for p in range(1, r + 1) for q in range(r - p + 1, r + p + 1) if (d - p * p) % q == 0]


def cube_root_floors(n):
    """The floors of the cube root of 2, with whole numbers only."""
    # The number is the only root above 1 of c3 x^3 + c2 x^2 + c1 x + c0.
    c, out = [1, 0, 0, -2], []
    for _ in range(n):
        def f(x, c=c):
            return ((c[0] * x + c[1]) * x + c[2]) * x + c[3]
        a, sign = 1, f(1) > 0
        while (f(a + 1) > 0) == sign and f(a + 1) != 0:
            a += 1
        out.append(a)
        c3, c2, c1, c0 = c
        s = [c3, 3 * a * c3 + c2, 3 * a * a * c3 + 2 * a * c2 + c1, f(a)]
        c = s[::-1]
    return out


def short_calculator(value, digits, n):
    """The floors that a calculator with so many digits shows."""
    getcontext().prec = digits
    x, out = +Decimal(value), []
    for _ in range(n):
        a = int(x)
        out.append(a)
        if x == a:
            break
        x = 1 / (x - a)
    getcontext().prec = 28
    return out


CUBE = cube_root_floors(40)

if __name__ == '__main__':
    print(walk(14, 7), pattern(14), chairs(14))
    assert [(p, q, a) for p, q, a in walk(14, 6)] == [(0, 1, 3), (3, 5, 1), (2, 2, 2), (2, 5, 1), (3, 1, 6), (3, 5, 1)]
    assert set(chairs(14)) == {(2, 2), (2, 5), (3, 1), (3, 5)}
    for p, q, a in walk(14, 5):
        x = (sqrt(14) + p) / q
        print(p, q, a, round(x, 4), 'back', round((p - sqrt(14)) / q, 4))
    # The three rows of the seating plan: divisors of 14 - P^2, and those between the limits.
    assert [[q for q in range(1, 14) if (14 - p * p) % q == 0] for p in (1, 2, 3)] == [[1, 13], [1, 2, 5, 10], [1, 5]]
    # The step from chair to chair, as in the text.
    assert 1 * 5 - 3 == 2 and (14 - 2 * 2) / 5 == 2 and 2 * 2 - 2 == 2 and (14 - 2 * 2) / 2 == 5
    # The mirror: y_k = -1 / back(x_k) climbs the tower, y_{k+1} = a_k + 1 / y_k.
    for d in (13, 14, 19, 61, 62):
        n, r = len(pattern(d)[1]), sqrt(d)
        w = walk(d, n + 1)
        y = [0] + [q / (r - p) for p, q, _ in w[1:]]
        assert all(abs(y[k + 1] - w[k][2] - 1 / y[k]) < 1e-6 for k in range(1, n))
        assert abs(y[1] - r - w[0][2]) < 1e-6 and abs(y[n] - 1 / (r - w[0][2])) < 1e-6
    # Floor one million.
    roof, per = pattern(14)
    assert (roof, per) == (3, [1, 2, 1, 6]) and per[(10**6 - 1) % 4] == 6
    # The calculator.
    getcontext().prec = 50
    exact = [3] + [1, 2, 1, 6] * 12
    for digits in (8, 10, 12):
        got = short_calculator(Decimal(14).sqrt(), digits, 40)
        bad = next((i for i, (g, e) in enumerate(zip(got, exact, strict=False)) if g != e), None)
        print(digits, 'digits: first wrong floor', bad, got[:bad + 3])
        getcontext().prec = 50
    want = {2: (1, [2]), 3: (1, [1, 2]), 5: (2, [4]), 6: (2, [2, 4]), 7: (2, [1, 1, 1, 4]), 8: (2, [1, 4]), 13: (3, [1, 1, 1, 1, 6]),
            14: (3, [1, 2, 1, 6]), 19: (4, [2, 1, 3, 1, 2, 8]), 61: (7, [1, 4, 3, 1, 2, 2, 1, 3, 4, 1, 14]),
            62: (7, [1, 6, 1, 14]), 63: (7, [1, 14]), 65: (8, [16])}
    for d, w in want.items():
        assert pattern(d) == w, (d, pattern(d))
    for d in range(2, 2000):
        if isqrt(d)**2 == d:
            continue
        roof, per = pattern(d)
        k, long = len(per), walk(d, 2 * len(per) + 2)
        assert per[-1] == 2 * roof and per[:-1] == per[:-1][::-1]
        assert [v[2] for v in long[1:]] == (per * 3)[:2 * k + 1]
        seats = {(p, q) for p, q, _ in long[1:]}
        assert len(seats) == k <= len(chairs(d)) < 2 * d and seats <= set(chairs(d))
        for (p, q, a), (p2, q2, _) in zip(long[1:], long[2:], strict=False):
            assert p + p2 == a * q and q * q2 == d - p2 * p2 and a == (p2 + isqrt(d)) // q
    # A chair can stay empty.
    empty = [d for d in range(2, 40) if isqrt(d)**2 != d and len(chairs(d)) > len(pattern(d)[1])]
    print('empty chairs at', empty, chairs(empty[0]), pattern(empty[0]))
    # [2; 1, 2, 1, ...] = 1 + root 3.
    y = 1 + sqrt(3)
    assert abs(y - (2 + 1 / (1 + 1 / y))) < 1e-12 and abs(y * y - 2 * y - 2) < 1e-12
    v = Fraction(2)
    for _ in range(12):
        v = 2 + 1 / (1 + 1 / v)
    assert abs(float(v) - y) < 1e-12
    print('1 + root 3', y)
    # [3; 5, 3, 5, ...]
    y = (15 + sqrt(285)) / 10
    assert abs(y - (3 + 1 / (5 + 1 / y))) < 1e-12
    print(CUBE)
    assert CUBE[:12] == [1, 3, 1, 5, 1, 1, 4, 1, 1, 8, 1, 14]
    print('longest up to 200', max((len(pattern(d)[1]), -d) for d in range(2, 201) if isqrt(d)**2 != d))
    print('ok')
