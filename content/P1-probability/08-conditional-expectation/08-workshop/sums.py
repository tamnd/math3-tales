"""The numbers of the workshop of P1 Chapter 8: rules for stopping on 32 rows, last year's best trees, a strip that is cut twice, and the puzzles."""
from fractions import Fraction as F
from itertools import product
from math import isclose, sqrt
from random import Random

LIGHT, HEAVY, MOST = 17, 23, 5
ROWS = tuple(product((LIGHT, HEAVY), repeat=MOST))                        # the 32 rows of five coins
RULES = {                                                               # stop(row, next): true if the evening ends before the next basket
    'all': lambda row, _: False,
    'iron': lambda row, _: HEAVY in row,
    'ahead': lambda row, _: sum(row) > 20 * len(row),
    'behind': lambda row, _: sum(row) < 20 * len(row),
    'peek': lambda row, w: w == LIGHT,
}
DIE = range(1, 7)
LONG = 24                                                               # the strip in centimetres


def play(name):
    """The baskets that are filled in each of the 32 rows."""
    out = []
    for coins in ROWS:
        row = ()
        for w in coins:
            if RULES[name](row, w):
                break
            row += (w,)
        out.append(row)
    return out


def mean(xs):
    xs = list(xs)
    return F(sum(xs)) / len(xs)


def card(name):
    """Mean number, mean weight, share of the evenings with more than 20 kg a basket, mean score."""
    rows = play(name)
    points = [sum(r) - 20 * len(r) for r in rows]
    return mean(map(len, rows)), mean(map(sum, rows)), F(sum(p > 0 for p in points), 32), mean(points)


def second(first):
    """The mean of the second year if the first year gave this sum. The soil die stays, the luck die is thrown again."""
    return mean([s + new for s, luck, new in product(DIE, repeat=3) if s + luck == first])


LAST = {y: sum(F(1, LONG * x) for x in range(y, LONG + 1)) for y in range(1, LONG + 1)}      # the chances of the last length

if __name__ == '__main__':
    assert card('all') == (5, 100, F(1, 2), 0)
    assert card('iron') == (F(31, 16), F(155, 4), F(1, 2), 0) and float(F(31, 16)) == 1.9375 and float(F(155, 4)) == 38.75
    n, kg, good, points = card('ahead')
    assert n == F(11, 4) and kg == 55
    assert points == 0 and good == F(11, 16)
    lost = [sum(r) - 20 * len(r) for r in play('ahead') if sum(r) < 20 * len(r)]
    assert sorted(lost) == [-15] + 4 * [-9] + 5 * [-3]
    assert len(lost) == 10 and sum(lost) == -66 and 22 * 3 == 66 and mean(lost) == F(-33, 5) and min(lost) == -15
    assert card('behind') == (n, 20 * n, F(5, 16), 0)
    n, kg, good, points = card('peek')
    assert n == F(31, 32) and kg == 23 * n and points == F(93, 32) and good == F(1, 2)
    assert isclose(float(points), 2.91, abs_tol=.005)
    # any rule that never peeks: try 3000 with a fixed start
    luck = Random(8)
    for _ in range(3000):
        stops = {(k, i) for k in range(MOST) for i in range(k + 1) if luck.random() < .3}
        total = 0
        for coins in ROWS:
            k = i = 0
            while k < MOST and (k, i) not in stops:
                i += coins[k] == HEAVY
                k += 1
            total += 6 * i - 3 * k
        assert total == 0

    # on paper: three baskets at most, stop when the score is above 0
    small = []
    for coins in product((3, -3), repeat=3):
        score = 0
        for c in coins:
            if score > 0:
                break
            score += c
        small.append(score)
    assert sorted(small) == [-9, -3, -3, 3, 3, 3, 3, 3] and sum(small) == 0

    # last year's best trees
    assert all(second(f) == F(f, 2) + F(7, 2) for f in range(2, 13))
    assert [float(second(f)) for f in (2, 4, 7, 10, 12)] == [4.5, 5.5, 7, 8.5, 9.5]
    best = [(s + a, s + b) for s, a, b in product(DIE, repeat=3) if s + a >= 10]
    bad = [(s + a, s + b) for s, a, b in product(DIE, repeat=3) if s + a <= 4]
    assert len(best) == len(bad) == 36 and mean(a for a, _ in best) == F(32, 3) and mean(b for _, b in best) == F(53, 6)
    assert mean(a for a, _ in bad) == F(10, 3) and mean(b for _, b in bad) == F(31, 6)
    assert isclose(53 / 6, 8.83, abs_tol=.01) and isclose(31 / 6, 5.17, abs_tol=.01)
    spread = sqrt(mean(b * b for _, b in best) - F(53, 6) ** 2)
    assert isclose(spread / sqrt(3), 1.08, abs_tol=.01)                  # three trees with a medal: about one basket
    # backwards: the best trees of the second year had been worse in the first
    assert mean(s + a for s, a, b in product(DIE, repeat=3) if s + b >= 10) == F(53, 6)

    # the strip
    assert sum(LAST.values()) == 1 and sum(y * p for y, p in LAST.items()) == F(27, 4) == (F(25, 2) + 1) / 2
    assert isclose(float(LAST[1]), .157, abs_tol=.001) and LAST[24] == F(1, 576)
    assert max(LAST, key=LAST.get) == 1 and .5 < sum(LAST[y] for y in range(1, 6)) < .52
    v = sum(y * y * p for y, p in LAST.items()) - F(27, 4) ** 2
    inside, between = mean(F(x * x - 1, 12) for x in range(1, 25)), F(LONG**2 - 1, 12) / 4
    assert v == inside + between
    assert [round(float(x), 1) for x in (inside, between, sqrt(v), sqrt(v / 10))] == [16.9, 12.0, 5.4, 1.7]

    # Puzzles
    assert mean(a for a, b in product(DIE, repeat=2) if a + b == 9) == F(9, 2)
    assert all(mean(a + b for a, b in product(DIE, repeat=2) if a == x) == x + F(7, 2) for x in DIE)
    # 3: two heads in a row
    m = F(6)
    assert m == F(1, 2) * (1 + m) + F(1, 4) * (2 + m) + F(1, 4) * 2
    ovens = [970, 1030, 1050, 1110]                                       # two loaves of each oven, 30 grams from its mean
    assert mean(x * x for x in ovens) - mean(ovens) ** 2 == 2500 == 50**2
    # 5: Y = X squared
    ys = [(-1, 1), (0, 0), (1, 1)]
    assert mean(x * y for x, y in ys) == 0 and mean((y - F(2, 3)) ** 2 for _, y in ys) == F(2, 9)
    even = {x: mean(y for y in DIE if y % 2 == x % 2) for x in DIE}
    high = {x: mean(y for y in DIE if (y > 3) == (x > 3)) for x in DIE}
    two = {x: mean(y for y in DIE if (y > 3) == (x > 3) and y % 2 == x % 2) for x in DIE}
    assert list(two.values()) == [2, 2, 2, 5, 5, 5] == list(high.values()) and set(even.values()) == {3, 4}
    miss = [mean((x - g[x]) ** 2 for x in DIE) for g in (even, high, two)]
    assert miss == [F(8, 3), F(2, 3), F(2, 3)]
    # 7: throws until the first six
    assert 6 * F(7, 2) == 21 == 5 * mean(range(1, 6)) + 6
    seen = [Random(8 + k) for k in range(4000)]
    totals = []
    for r in seen:
        t = 0
        while (w := r.randint(1, 6)) != 6:
            t += w
        totals.append(t + 6)
    assert abs(sum(totals) / 4000 - 21) < 1.2
    print('all right')
