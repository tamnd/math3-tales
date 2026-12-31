"""The numbers of P1 7.4: two kites on one hook, two small kites with flat pulls, and gusts from two sides."""
import random
from fractions import Fraction as Q
from math import comb, exp, factorial

RED = [Q(1, 10), Q(2, 10), Q(4, 10), Q(3, 10)]   # pull 0, 1, 2, 3 kilograms
BLUE = [Q(5, 10), Q(3, 10), Q(2, 10)]            # pull 0, 1, 2 kilograms
HOLDS = 3


def convolve(p, q):
    out = [Q(0)] * (len(p) + len(q) - 1)
    for j, a in enumerate(p):
        for i, b in enumerate(q):
            out[j + i] += a * b
    return out


SUM = convolve(RED, BLUE)


def slide(p, q, k):
    """The same by the strip: the reversed list q lies so that its 0 is below the place k."""
    return sum(p[j] * q[k - j] for j in range(len(p)) if 0 <= k - j < len(q))


def mean(p):
    return sum(k * v for k, v in enumerate(p))


def aligned(p, q):
    """The sum if both pulls hang on the same wind: the strongest days of the one are those of the other."""
    def value(law, u):
        for k, v in enumerate(law):
            if u < v:
                return k
            u -= v
    out = [Q(0)] * (len(p) + len(q) - 1)
    for t in range(10):
        out[value(p, Q(t, 10)) + value(q, Q(t, 10))] += Q(1, 10)
    return out


def roof(s):
    return s if s <= 1 else 2 - s


def roof_below(s):
    return s * s / 2 if s <= 1 else 1 - (2 - s) ** 2 / 2


def poisson(a, k):
    return exp(-a) * a ** k / factorial(k)


if __name__ == '__main__':
    assert [float(v) for v in SUM] == [.05, .13, .28, .31, .17, .06] and sum(SUM) == 1
    assert SUM == [slide(RED, BLUE, k) for k in range(6)]
    assert [RED[3] * BLUE[0], RED[2] * BLUE[1], RED[1] * BLUE[2]] == [Q(15, 100), Q(12, 100), Q(4, 100)]
    assert sum(SUM[HOLDS + 1:]) == Q(23, 100) and sum(SUM[5:]) == Q(6, 100)
    assert (mean(RED), mean(BLUE), mean(SUM)) == (Q(19, 10), Q(7, 10), Q(26, 10))
    assert max(range(4), key=RED.__getitem__) == 2 and max(range(3), key=BLUE.__getitem__) == 0 and max(range(6), key=SUM.__getitem__) == 3
    same = aligned(RED, BLUE)
    assert sum(same[4:]) == Q(3, 10) and mean(same) == mean(SUM)
    # two flat pulls
    assert roof(Q(6, 10)) == Q(6, 10) == roof(Q(14, 10))
    assert roof_below(Q(1, 2)) == Q(1, 8) and roof_below(Q(3, 2)) == Q(7, 8)
    r, n = random.Random(74), 200_000
    s = [r.random() + r.random() for _ in range(n)]
    for a in (.5, 1, 1.5):
        assert abs(sum(v <= a for v in s) / n - roof_below(a)) < .004
    assert abs(sum(2 * r.random() <= .5 for _ in range(n)) / n - .25) < .004
    # gusts
    assert 4 + 12 + 9 == 25 == (2 + 3) ** 2
    for k in range(12):
        assert abs(sum(poisson(2, j) * poisson(3, k - j) for j in range(k + 1)) - poisson(5, k)) < 1e-12
    assert round(poisson(5, 2), 3) == .084
    # coins: n throws and then m more
    p = Q(1, 3)
    b = [[comb(m, k) * p ** k * (1 - p) ** (m - k) for k in range(m + 1)] for m in (4, 6, 10)]
    assert convolve(b[0], b[1]) == b[2]
    # the shepherd's three dice
    die = [Q(0)] + [Q(1, 6)] * 6
    two = convolve(die, die)
    assert [two[k] * 36 for k in range(2, 13)] == [1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1]
    # Simpson: errors -5 to 5 seconds, weights 1 to 6 to 1
    one = [Q(min(k, 10 - k) + 1, 36) for k in range(11)]
    six = [Q(1)]
    for _ in range(6):
        six = convolve(six, one)
    good = sum(v for k, v in enumerate(six) if abs(k - 30) <= 6)
    assert sum(one[4:7]) == Q(16, 36) and good == Q(788814800, 788814800 + 299576368) and round(float(good), 3) == .725
    print('ok')
