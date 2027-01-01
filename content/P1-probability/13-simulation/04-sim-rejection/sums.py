"""The numbers of P1 13.4: peas in a box over the curve 20 x (1 - x)^3. Start 2100, 600 throws."""
from fractions import Fraction as Q
from math import gamma, pi, sqrt

BIG, TIMES, GONG = 2_147_483_647, 16_807, 2100
LID = Q(135, 64)
THROWS = 600


def fair(start, turns):
    out, x = [], start
    for _ in range(turns):
        x = TIMES * x % BIG
        out.append(x / BIG)
    return out


def f(x):
    """The height of the curve of the bottles at the part x of the hour."""
    return 20 * x * (1 - x) ** 3


def upto(x):
    """The area under the curve up to x: 20 (x^2/2 - x^3 + 3x^4/4 - x^5/5)."""
    return 10 * x**2 - 20 * x**3 + 15 * x**4 - 4 * x**5


def peas(lid, throws=THROWS):
    u = fair(GONG, 2 * throws)
    return [(a, b * float(lid)) for a, b in zip(u[::2], u[1::2], strict=True)]


PEAS = peas(LID)
KEPT = [x for x, y in PEAS if y < f(x)]
QUARTERS = [sum(k / 4 <= x < (k + 1) / 4 for x in KEPT) for k in range(4)]


def low_lid(lid):
    """The shares of the four quarters if the lid is too low: the law is then cut off at the lid."""
    n = 40000
    g = [min(f((k + .5) / n), lid) for k in range(n)]
    return [sum(g[k * n // 4:(k + 1) * n // 4]) / sum(g) for k in range(4)], sum(g) / n


def minute(x):
    return 60 * x


if __name__ == '__main__':
    # the curve: area 1, top at a quarter past nine, 27 : 16 : 3
    assert upto(Q(1)) == 1 and max(f(Q(k, 1000)) for k in range(1001)) == f(Q(1, 4)) == LID == Q(20 * 27, 4 * 64)
    assert [f(Q(k, 4)) / LID * 27 for k in (1, 2, 3)] == [27, 16, 3] and f(Q(1, 2)) == Q(5, 4)
    for x in (Q(1, 10), Q(1, 4), Q(1, 2), Q(4, 5)):  # the slope, by a difference that is exact up to h^2
        h = Q(1, 10**6)
        assert abs((f(x + h) - f(x - h)) / (2 * h) - 20 * (1 - x) ** 2 * (1 - 4 * x)) < Q(1, 10**9)
    assert round(float(f(Q(24, 100))), 3) == round(float(f(Q(26, 100))), 3) == 2.107 and f(Q(0)) == f(Q(1)) == 0
    assert [upto(Q(k, 4)) for k in (1, 2, 3)] == [Q(376, 1024), Q(13, 16), Q(1008, 1024)]
    for k in range(1, 5):  # the same areas with thin boards
        assert abs(sum(f((j + .5) / 4000 * k / 4) for j in range(4000)) * k / 16000 - upto(k / 4)) < 1e-6
    shares = [upto(Q(k + 1, 4)) - upto(Q(k, 4)) for k in range(4)]
    assert [round(1000 * s) for s in shares] == [367, 445, 172, 16]
    assert [round(600 * s) for s in shares] == [220, 267, 103, 9]
    # the first peas
    first = [(round(x, 4), round(y, 3), round(f(x), 3), y < f(x)) for x, y in PEAS[:9]]
    print(first)
    assert [p[3] for p in first] == [False] * 5 + [True, False, True, True]
    assert [round(minute(x)) for x, y in PEAS[:9] if y < f(x)] == [21, 16, 25]
    v = fair(GONG, 12)
    print([round(a, 4) for a in v])
    # twenty bottles
    need, got = 0, 0
    while got < 20:
        got += PEAS[need][1] < f(PEAS[need][0])
        need += 1
    print('peas for twenty bottles', need, sorted(round(minute(x)) for x in KEPT[:20]))
    # 600 throws
    p, n = float(1 / LID), len(KEPT)
    print('kept', n, THROWS * p, sqrt(THROWS * p * (1 - p)), QUARTERS)
    assert n == 296 and round(THROWS * p) == 284 and round(sqrt(THROWS * p * (1 - p))) == 12
    assert QUARTERS == [107, 140, 45, 4] and [round(n * float(s)) for s in shares] == [109, 132, 51, 5]
    assert [round(sqrt(n * float(s) * (1 - float(s)))) for s in shares] == [8, 9, 6, 2]
    # Oliver keeps every pea
    pushed = [sum(k / 4 <= x < (k + 1) / 4 for x, _ in PEAS) for k in range(4)]
    assert pushed == [161, 166, 142, 131] and round(sqrt(600 / 4 * 3 / 4)) == 11
    # the short drawer
    low, area = low_lid(1.5)
    assert [round(1000 * s) for s in low] == [355, 427, 199, 18] and round(area / 1.5, 3) == .575
    print('short drawer', low, area / 1.5)
    # the shape alone, the balls, the questions
    assert Q(27, 256) == LID / 20 and Q(1, 4) * Q(3, 4) ** 3 == Q(27, 256)
    assert [round(pi ** (d / 2) / gamma(d / 2 + 1) / 2**d, 4) for d in (2, 3, 10)] == [.7854, .5236, .0025]
    assert Q(8, 6) == Q(4, 3)
