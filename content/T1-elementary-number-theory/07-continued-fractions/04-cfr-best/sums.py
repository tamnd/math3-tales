"""The numbers of T1 7.4: the wheels for 0.2422 days, and for pi."""
from fractions import Fraction as F
from math import ceil, floor, isqrt, pi, sqrt

YEAR = F(2422, 10000)  # the part of a day that a year has beyond 365 days


def convergents(x, count=30):
    p, q, p1, q1, out = 1, 0, 0, 1, []
    while len(out) < count:
        a = floor(x)
        p, p1, q, q1 = a * p + p1, p, a * q + q1, q
        out.append((p, q))
        if x == a:
            break
        x = 1 / (x - a)
    return out


def turn(q, x=YEAR):
    """The nearest number of leap days p after q years, and the error q x - p in days."""
    p = round(q * x)
    return p, q * x - p


TOWER = convergents(YEAR)
RULES = [(1, 4), (7, 29), (8, 33), (31, 128), (97, 400)]
LASTS = [round(1 / abs(F(p, q) - YEAR)) for p, q in RULES]  # years until the calendar is one day off

if __name__ == '__main__':
    assert TOWER[:5] == [(0, 1), (1, 4), (7, 29), (8, 33), (31, 128)]
    x, floors = YEAR, []
    while True:
        floors.append(floor(x))
        if x == floors[-1]:
            break
        x = 1 / (x - floors[-1])
    assert floors == [0, 4, 7, 1, 3, 4, 1, 1, 1, 2]
    # the table of one full turn
    show = {1: (0, .2422), 4: (1, -.0312), 25: (6, .055), 29: (7, .0238), 30: (7, .266), 33: (8, -.0074), 128: (31, .0016)}
    for q, (p, e) in show.items():
        assert turn(q) == (p, F(str(e))), q
    # the records among all wheels up to 128 teeth
    best, records = 9, []
    for q in range(1, 129):
        if abs(turn(q)[1]) < best:
            best = abs(turn(q)[1])
            records.append(q)
    assert records == [1, 4, 29, 33, 128]
    assert abs(turn(30)[1] / 30) > abs(turn(4)[1] / 4)
    # mixtures
    assert (29 - 4, 7 - 1) == (25, 6) and F('0.0238') + F('0.0312') == F('0.055')
    assert (9 * 29 - 7 * 33, 9 * 7 - 7 * 8) == (30, 7) and 9 * F('0.0238') + 7 * F('0.0074') == F('0.266') and 9 * .0238 == .2142
    assert 29 * 8 - 33 * 7 == 1 and round(24 * 60 * .0312) == 45 and round(24 * .266, 1) == 6.4
    # Oliver's wheel, worked out line by line
    assert (29 * 8, 33 * 8, 30 * 8) == (232, 264, 240) and (7 * 33, 8 * 33, 7 * 33) == (231, 264, 231) and 7 * 9 + 8 * -7 == 7
    # each other wheel is a mixture with opposite signs, checked for all wheels below 128 teeth and all p
    for n in range(len(TOWER) - 1):
        (p0, q0), (p1, q1) = TOWER[n], TOWER[n + 1]
        d = p0 * q1 - p1 * q0
        assert abs(d) == 1
        for q in range(1, min(q1, 129)):
            for p in range(0, q + 1):
                u, v = (p * q1 - p1 * q) * d, (p0 * q - p * q0) * d
                assert u * p0 + v * p1 == p and u * q0 + v * q1 == q
                if p * q0 != p0 * q:
                    assert u * v < 0 and abs(q * YEAR - p) >= abs(q0 * YEAR - p0) + abs(q1 * YEAR - p1)
    # two meanings of best
    err = {r: abs(F(*r) - YEAR) for r in [(8, 33), (15, 62), (23, 95), (31, 128)]}
    assert err[(23, 95)] < err[(8, 33)] < err[(15, 62)] and 95 * YEAR - 23 == F('0.009')
    assert (7 + 8, 29 + 33) == (15, 62) and (7 + 16, 29 + 66) == (23, 95) and (7 + 24, 29 + 99) == (31, 128)
    assert [round(float(e), 5) for e in err.values()] == [.00022, .00026, .00009, .00001]
    assert LASTS == [128, 1218, 4459, 80000, 3333]
    # pi: the wheel with 113 teeth
    near = lambda n: min((abs(pi - round(q * pi) / q), q) for q in range(1, n + 1))[1]
    assert abs(113 * pi - 355) < 3.1e-5 and abs(113 * pi - 355) > 3e-5 and near(100) == 99 and near(400) == 113 and round(99 * pi) == 311
    assert abs(pi - 355 / 113) < 2.7e-7 and abs(pi - 52163 / 16604) < abs(pi - 355 / 113)
    assert all(abs(pi - round(q * pi) / q) > abs(pi - 355 / 113) for q in range(1, 16604) if q % 113)
    assert 292 * 113 + 106 == 33102 and round(abs(7 * pi - 22), 4) == .0089 and round(abs(106 * pi - 333), 4) == .0088
    # the test 1/(2 q^2), and the error times q^2
    assert abs(pi - 22 / 7) < 1 / 98 and abs(pi - 333 / 106) > 1 / (2 * 106 ** 2) and abs(pi - 355 / 113) < 1 / (2 * 113 ** 2)
    assert round(113 ** 2 * abs(pi - 355 / 113), 3) == .003 and round(49 * abs(pi - 22 / 7), 3) == .062
    gold = (1 + sqrt(5)) / 2
    steps = [(1, 1), (2, 1), (3, 2), (5, 3), (8, 5), (13, 8), (21, 13), (34, 21)]
    assert [round(q * q * abs(gold - p / q), 3) for p, q in steps] == [.618, .382, .472, .438, .451, .446, .448, .447] and round(1 / sqrt(5), 3) == .447
    # general checks for the roots of 2 to 40: Dirichlet, Legendre, best for one turn
    for d in range(2, 41):
        if isqrt(d) ** 2 == d:
            continue
        r = sqrt(d)
        a, P, Q, c = isqrt(d), 0, 1, []
        p, q, p1, q1 = 1, 0, 0, 1
        while q < 400:
            p, p1, q, q1 = a * p + p1, p, a * q + q1, q
            c.append((p, q))
            P = a * Q - P
            Q = (d - P * P) // Q
            a = (P + isqrt(d)) // Q
        for N in range(1, 200):
            assert min(abs(k * r - round(k * r)) for k in range(1, N + 1)) < 1 / N
        for k in range(1, 200):
            z = round(k * r)
            f = F(z, k)
            if abs(r - z / k) < 1 / (2 * k * k):
                assert (f.numerator, f.denominator) in c
        for (p, q), (_, q2) in zip(c, c[1:], strict=False):
            for k in range(1, min(q2, 200)):
                for z in (floor(k * r), ceil(k * r)):
                    if F(z, k) != F(p, q):
                        assert abs(k * r - z) > abs(q * r - p) - 1e-12
    # think about it
    assert round(abs(5 * sqrt(2) - 7), 3) == .071 and round(abs(3 * sqrt(2) - 4), 3) == .243 and round(abs(2 * sqrt(2) - 3), 3) == .172
    assert (3 - 1, 2 - 1) == (2, 1) and (3 * 1 - 0, 1) == (3, 1) and (7 - 3, 5 - 2) == (4, 3)
    assert F(355, 113) == F(3 + 16 * 22, 1 + 16 * 7)
    print('ok')
