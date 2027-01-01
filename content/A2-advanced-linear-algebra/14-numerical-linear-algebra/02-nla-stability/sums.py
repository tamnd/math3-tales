"""The numbers of A2 14.2. The engine keeps three digits: nearest number after each operation, a tie goes to the larger one in size."""
import random
from fractions import Fraction as F
from math import hypot, log10, sqrt

U = F(1, 200)


def fl(x, digits=3):
    x = F(x)
    if x == 0:
        return x
    size, unit = abs(x), F(1)
    while size >= unit * 10:
        unit *= 10
    while size < unit:
        unit /= 10
    unit /= 10 ** (digits - 1)
    n = (size / unit + F(1, 2)).__floor__()
    return n * unit * (1 if x > 0 else -1)


def engine(first, second):
    """Elimination in the engine. A line is (a, b, r) for ax + by = r. It takes a multiple of the first line from the second."""
    (a, b, r), (c, d, s) = [[fl(v) for v in line] for line in (first, second)]
    m = fl(c / a)
    d2, s2 = fl(d - fl(m * b)), fl(s - fl(m * r))
    y = fl(s2 / d2)
    x = fl(fl(r - fl(b * y)) / a)
    return dict(m=m, d=d2, s=s2, x=x, y=y)


def exact(first, second):
    (a, b, r), (c, d, s) = first, second
    det = F(a) * d - F(b) * c
    return (F(r) * d - F(b) * s) / det, (F(a) * s - F(r) * c) / det


SMALL = F(1, 10000)
ONE, TWO = (SMALL, 1, 1), (1, 1, 2)
TOP, OTHER, TRUE = engine(ONE, TWO), engine(TWO, ONE), exact(ONE, TWO)
RODS = ((1, 1, 2), (1, F('1.01'), F('2.003')))
RODS_TRUE, RODS_ENGINE = exact(*RODS), engine(*RODS)


def growth(a):
    """Elimination with partial pivoting: the largest number met, divided by the largest at the start. It returns the columns on the right too."""
    a, n = [row[:] for row in a], len(a)
    start = top = max(abs(v) for row in a for v in row)
    last = [[row[-1] for row in a]]
    for k in range(n - 1):
        p = max(range(k, n), key=lambda i: abs(a[i][k]))
        a[k], a[p] = a[p], a[k]
        for i in range(k + 1, n):
            m = a[i][k] / a[k][k]
            assert abs(m) <= 1
            for j in range(k, n):
                a[i][j] -= m * a[k][j]
            top = max(top, max(abs(v) for v in a[i][k + 1:]))
        last.append([row[-1] for row in a])
    return top / start, last


def wilkinson(n):
    return [[F(1) if i == j or j == n - 1 else F(-1) if i > j else F(0) for j in range(n)] for i in range(n)]


def chance_growth(sizes, times=25, seed=14):
    dice = random.Random(seed)
    return [sum(growth([[dice.gauss(0, 1) for _ in range(n)] for _ in range(n)])[0] for _ in range(times)) / times for n in sizes]


SIZES = list(range(2, 31, 2))
LAST = growth(wilkinson(4))[1]

if __name__ == '__main__':
    assert (TOP['m'], TOP['d'], TOP['s'], TOP['y'], TOP['x']) == (10000, -10000, -10000, 1, 0)
    assert (OTHER['m'], OTHER['d'], OTHER['s'], OTHER['y'], OTHER['x']) == (SMALL, 1, 1, 1, 1)
    assert TRUE == (F(10000, 9999), F(9998, 9999)) and SMALL * TRUE[0] + TRUE[1] == 1 and sum(TRUE) == 2
    assert [round(float(v), 4) for v in TRUE] == [1.0001, 0.9999]
    # the second slip is burnt: with 3 in place of 2 the first order gives the same answer
    assert (engine(ONE, (1, 1, 3))['x'], engine(ONE, (1, 1, 3))['y']) == (0, 1) and exact(ONE, (1, 1, 3))[0] > 2
    assert fl(-9999) == fl(-9998) == fl(-9997) == -10000 and fl(-9990) == -9990
    # the near question
    assert exact((SMALL, 1, 1 + SMALL), TWO) == (1, 1) and fl(1 + SMALL) == 1 and SMALL < U
    # (0, 1) in the second line s x + t y = r needs t = r, and t was 1 and r was 2
    assert min(max(abs(F(k, 1000) - 1), abs(F(k, 1000) - 2)) for k in range(0, 4000)) == F(1, 2)
    # the nearest question for each answer: the gap of a line is shared among its numbers, in proportion to what they work on
    def nearest(line, x, y):
        a, b, r = map(F, line)
        gap = r - a * x - b * y
        move = abs(gap) / (abs(x) + abs(y) + 1)
        sign = 1 if gap > 0 else -1
        moved = (a + sign * move * ((x > 0) - (x < 0)), b + sign * move * ((y > 0) - (y < 0)), r - sign * move)
        assert moved[0] * x + moved[1] * y == moved[2]
        return move
    assert max(nearest(ONE, 0, 1), nearest(TWO, 0, 1)) == F(1, 2)
    assert max(nearest(ONE, 1, 1), nearest(TWO, 1, 1)) == SMALL / 3 and round(float(SMALL / 3), 6) == 0.000033
    assert round(float(1 - TRUE[1]), 4) == 0.0001
    # the table of products
    col, row = (F(1), F('1.01')), (F('1.01'), F('1.02'))
    P = [[fl(c * r) for r in row] for c in col]
    assert P == [[F('1.01'), F('1.02')], [F('1.02'), F('1.03')]] and [col[1] * r for r in row] == [F('1.0201'), F('1.0302')]
    assert P[0][0] * P[1][1] == F('1.0403') and P[0][1] * P[1][0] == F('1.0404')
    # the largest one on top
    assert [[int(v) for v in c] for c in LAST] == [[1, 1, 1, 1], [1, 2, 2, 2], [1, 2, 4, 4], [1, 2, 4, 8]]
    for n in range(2, 12):
        assert growth(wilkinson(n))[0] == 2 ** (n - 1)
    assert 63 < 2 ** 59 * 2.0 ** -53 < 65
    assert max(chance_growth(SIZES)) < 10
    # the rods
    assert RODS_TRUE == (F('1.7'), F('0.3')) and (RODS_ENGINE['x'], RODS_ENGINE['y']) == (2, 0)
    assert RODS_TRUE[0] + RODS_TRUE[1] == 2 and RODS_TRUE[0] + F('1.01') * RODS_TRUE[1] == F('2.003')
    big, small = (2.01 + sqrt(2.01 ** 2 - 4 * .01)) / 2, (2.01 - sqrt(2.01 ** 2 - 4 * .01)) / 2
    kappa = big / small
    assert round(kappa) == 402 and round(log10(kappa), 1) == 2.6
    back = .003 / hypot(2, 2.003)
    ahead = hypot(.3, .3) / hypot(1.7, .3)
    assert round(back * 100, 3) == 0.106 and round(402 * .106) == 43 and round(ahead * 100) == 25 and round(kappa * back * 100) == 43 and ahead <= kappa * back
    # the rule with the plate moving too: 2 kappa eta/(1 - kappa eta), tried with many small changes
    dice = random.Random(2)
    for _ in range(2000):
        eta = 10 ** dice.uniform(-6, -3.5)
        turn = [dice.gauss(0, 1) for _ in range(6)]
        size = sqrt(sum(v * v for v in turn[:4]))  # at least the largest stretch
        da, db = [v / size * eta * big for v in turn[:4]], [v / hypot(*turn[4:]) * eta * hypot(2, 2.003) for v in turn[4:]]
        x, y = exact((1 + da[0], 1 + da[1], 2 + db[0]), (1 + da[2], 1.01 + da[3], 2.003 + db[1]))
        assert hypot(float(x) - 1.7, float(y) - .3) / hypot(1.7, .3) <= 2 * kappa * eta / (1 - kappa * eta)
    # the answers of the questions at the end
    a, b = ONE, (1, 1, 4)
    assert (engine(a, b)['x'], engine(a, b)['y']) == (0, 1) and fl(-9996) == -10000
    assert (engine(b, a)['x'], engine(b, a)['y']) == (3, 1) and fl(1 - 4 * SMALL) == 1
    assert exact((SMALL, 1, F('1.0003')), b) == (3, 1)
    print('ok', [round(v, 1) for v in chance_growth(SIZES)])
