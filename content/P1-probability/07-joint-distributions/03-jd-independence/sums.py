"""The numbers of P1 7.3: two winds, a feast, a month with thunderstorms, the kites once more and the two ribbons."""
import random
from fractions import Fraction as Q
from itertools import combinations

# chances that the sea wind is fair and that the hill wind is calm
MONTHS = {'May': (Q(55, 100), Q(50, 100)), 'June': (Q(70, 100), Q(30, 100)), 'September': (Q(30, 100), Q(60, 100))}
SEA = (Q(12, 100), Q(55, 100), Q(33, 100))   # calm, fair, wild in May
HILL = (Q(50, 100), Q(40, 100), Q(10, 100))  # calm, fair, wild in May
MAY = [[1000 * a * b for a in SEA] for b in HILL]          # MAY[hill][sea], days in a thousand
STORM = [[72, 275, 153], [48, 220, 132], [0, 55, 45]]      # the same edges, with thunderstorms
KITES = [[17, 6, 2], [9, 23, 13], [1, 8, 21]]              # KITES[pull - 1][height - 1]
OLIVER = [[7, 9, 9], [12, 17, 16], [8, 11, 11]]


def edges(t):
    return [sum(row) for row in t], [sum(c) for c in zip(*t, strict=True)]


def product_table(t):
    rows, columns = edges(t)
    return [[Q(r * c, sum(rows)) for c in columns] for r in rows]


def subsets():
    return [s for k in range(4) for s in combinations(range(3), k)]


def rectangles(t):
    """True if each question about the columns and each about the rows multiply."""
    rows, columns = edges(t)
    n = sum(rows)
    return all(n * sum(t[i][j] for i in b for j in a) == sum(columns[j] for j in a) * sum(rows[i] for i in b) for a in subsets() for b in subsets())


if __name__ == '__main__':
    assert {m: float(a * b) for m, (a, b) in MONTHS.items()} == {'May': .275, 'June': .21, 'September': .18}
    assert MAY == [[60, 275, 165], [48, 220, 132], [12, 55, 33]] and edges(MAY) == ([500, 400, 100], [120, 550, 330])
    assert 275 + 165 + 220 + 132 == 792 == 1000 * Q(88, 100) * Q(90, 100)
    assert rectangles(MAY) and not rectangles(STORM) and not rectangles(KITES)
    assert edges(STORM) == edges(MAY) and STORM[1] == MAY[1] and [r[1] for r in STORM] == [r[1] for r in MAY]
    assert Q(12, 100) * Q(10, 100) * 1000 == 12
    assert [[round(v) for v in row] for row in product_table(KITES)] == OLIVER
    assert Q(36, 100) * Q(70, 100) == Q(252, 1000) and KITES[0][2] + KITES[1][2] == 15
    # the lamps
    assert Q(1, 100) ** 2 == Q(1, 10000)
    # the ribbons: left one in the right half, right one in the left half
    r, n = random.Random(7), 200_000
    pairs = [sorted((r.random(), r.random())) for _ in range(n)]
    assert abs(sum(x > .5 for x, y in pairs) / n - .25) < .004 and abs(sum(y < .5 for x, y in pairs) / n - .25) < .004
    assert not any(x > .5 and y < .5 for x, y in pairs) and Q(1, 4) * Q(1, 4) == Q(1, 16)
    print('ok')
