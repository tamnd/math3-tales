"""The numbers of the workshop of N2 Chapter 2: rice on a sheet, two lakes in a piece of foil, two old rules, and the puzzles."""
from fractions import Fraction as F
from math import ceil, hypot, sin, sqrt
from random import Random

SHEET = 16


def folds(apart):
    """The smallest number of strips each way for which the diagonal of a square is shorter than the distance."""
    n = ceil(SHEET * sqrt(2) / apart)
    return n + 1 if SHEET * sqrt(2) / n >= apart else n


def alice():
    """Seven grains, one in the middle of the sheet and six round it at the distance 8."""
    a = 4 * sqrt(3)
    return [(8, 8), (16, 8), (0, 8), (12, 8 + a), (4, 8 + a), (12, 8 - a), (4, 8 - a)]


def thrown():
    """Sixty grains of rice, thrown on the sheet with random numbers."""
    rng = Random(17175)
    return [(SHEET * rng.random(), SHEET * rng.random()) for _ in range(60)]


def heaps(grains):
    """How many grains lie in each of the nine small squares, the lowest row first."""
    counts = [[0] * 3 for _ in range(3)]
    for x, y in grains:
        counts[int(3 * y / SHEET)][int(3 * x / SHEET)] += 1
    return counts


def foil(x, y):
    """Two hollows at (-1, 0) and (1, 0) and a pass of height 1 at (0, 0)."""
    return (x * x - 1) ** 2 + y * y


def barn(x, y):
    return x * y ** 3 / (x * x + y ** 6)


def well(x, y):
    return x * x * y * y / (x * x + y ** 4)


def along(rule, k, y):
    """The height on the way x = y^k."""
    return rule(y ** k, y)


if __name__ == '__main__':
    table = [(d, (SHEET // d + 1) ** 2, n := folds(d), round(SHEET * sqrt(2) / n, 2), n * n) for d in (8, 4, 2, 1)]
    assert table == [(8, 9, 3, 7.54, 9), (4, 25, 6, 3.77, 36), (2, 81, 12, 1.89, 144), (1, 289, 23, .98, 529)]
    assert round(16 / 3, 2) == 5.33
    seven = alice()
    assert len(seven) == 7 and all(0 <= z <= SHEET for g in seven for z in g)
    assert all(hypot(a[0] - b[0], a[1] - b[1]) > 8 - 1e-9 for a in seven for b in seven if a != b)
    # there is no room for an eighth grain
    assert all(min(hypot(a[0] - x / 10, a[1] - y / 10) for a in seven) < 8 for x in range(161) for y in range(161))
    assert sum(map(sum, heaps(thrown()))) == 60 and max(map(max, heaps(thrown()))) == 11 > 60 / 9
    # no grain of the picture lies on a fold
    assert min(abs(z - SHEET * k / 3) for g in thrown() for z in g for k in (1, 2)) > .2
    print(heaps(thrown()))

    assert (foil(-1, 0), foil(1, 0), foil(0, 0), foil(0, .5)) == (0, 0, 1, 1.25)
    assert all(foil(0, k / 50) >= 1 for k in range(-100, 101)) and max(foil(k / 100, 0) for k in range(-100, 101)) == 1
    # the channel over the pass is 2 sqrt(c - 1) wide
    assert [round(2 * sqrt(c - 1), 2) for c in (1.01, 1.04, 1.25)] == [.2, .4, 1.0]

    tries = [[round(along(rule, k, y), 5) for y in (.5, .05)] for rule in (barn, well) for k in (1, 2, 3, 4)]
    assert tries[:4] == [[.23529, .0025], [.4, .04988], [.5, .5], [.4, .04988]]
    assert tries[4:] == [[.2, .00249], [.125, .00125], [.05, .00001], [.01471, 0]]
    # for a fixed y the height behind the barn is largest at x = y^3, the height at the well grows with x
    assert all(barn(F(k, 1000), F(1, 2)) <= F(1, 2) for k in range(1, 2001))
    assert well(F(1, 4), F(1, 2)) == F(1, 8) < well(F(1, 2), F(1, 2)) < well(F(1), F(1, 2))
    half = F(1, 2)
    for y in (F(1, 2), F(1, 20), F(1, 200)):
        assert barn(y ** 3, y) == half and well(y * y, y) == y * y / 2
        assert hypot(y ** 3, y) < 2 * y
    assert [F(1, 2) ** 3, F(1, 20) ** 3, F(1, 200) ** 3] == [F(1, 8), F(1, 8000), F(1, 8000000)]
    assert barn(F(1, 4), F(1, 2)) == F(2, 5) and round(barn(.0025, .05), 2) == .05
    assert round(well(.5, .5), 2) == .2 and round(barn(.5, .2), 3) == .016
    ring = [(k / 400, j / 400) for k in range(1, 41) for j in range(1, 41) if hypot(k, j) < 40]
    assert max(well(x, y) for x, y in ring) < .01
    # how wide the old wall of tale 2.4 is where it is a quarter step high: (2 + sqrt 3) y^2 - (2 - sqrt 3) y^2
    assert [round(2 * sqrt(3) * y * y, 6) for y in (1, .1, .01)] == [3.464102, .034641, .000346]

    # the puzzles
    assert hypot(1 / 13, 1 / 14) > .1 > hypot(1 / 14, 1 / 15) and round(hypot(1 / 14, 1 / 15), 3) == .098 and round(hypot(1 / 13, 1 / 14), 3) == .105
    assert all(abs((x ** 3 - y ** 3) / (x * x + y * y)) <= 2 * hypot(x, y) for x in (-3, -.1, .2, 5) for y in (-4, .01, .3, 2))
    assert all(abs(sin(x + y) - sin(x + y + 2 * e)) <= .1 for x in range(5) for y in range(5) for e in (.05 / sqrt(2), -.05 / sqrt(2)))
    print('ok')
