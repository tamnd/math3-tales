"""The numbers of P1 8.4: the spread of twenty trees, between the soils and inside them."""
from fractions import Fraction as F

TREES = {'sand': (1, 1, 2, 2, 2, 2, 2, 2, 2, 4), 'clay': (4, 4, 5, 6, 6), 'loam': (5, 6, 7, 8, 9)}
SOILS = tuple(TREES)
ALL = [y for s in SOILS for y in TREES[s]]


def mean(ys):
    return F(sum(ys), len(ys))


def var(ys):
    m = mean(ys)
    return mean([(y - m) ** 2 for y in ys])


G = {s: mean(TREES[s]) for s in SOILS}
SHARE = {s: F(len(TREES[s]), 20) for s in SOILS}


def squares(soil):
    """Sums of squares for one soil: from the mean of all, between, inside."""
    ys, g = TREES[soil], G[soil]
    return sum((y - 4) ** 2 for y in ys), len(ys) * (g - 4) ** 2, sum((y - g) ** 2 for y in ys)


def raked():
    """The trees if each soil had the mean 4 and the trees kept their differences inside the soil."""
    return {s: [y - G[s] + 4 for y in TREES[s]] for s in SOILS}


if __name__ == '__main__':
    assert mean(ALL) == 4 and var(ALL) == F(11, 2) and round(5.5 ** .5, 2) == 2.35
    assert {s: var(TREES[s]) for s in SOILS} == {'sand': F(3, 5), 'clay': F(4, 5), 'loam': 2}
    assert [squares(s) for s in SOILS] == [(46, 40, 6), (9, 5, 4), (55, 45, 10)]
    assert (46 + 9 + 55, 40 + 5 + 45, 6 + 4 + 10) == (110, 90, 20) and (F(110, 20), F(90, 20), F(20, 20)) == (F(11, 2), F(9, 2), 1)
    between = sum(SHARE[s] * (G[s] - 4) ** 2 for s in SOILS)
    inside = sum(SHARE[s] * var(TREES[s]) for s in SOILS)
    assert (between, inside) == (F(9, 2), 1) and between + inside == var(ALL)
    # the tree of nine baskets: 5 = 3 + 2, but 25 is not 9 + 4
    assert 9 - 4 == (7 - 4) + (9 - 7) and 5 ** 2 - 3 ** 2 - 2 ** 2 == 12 == 2 * 3 * 2
    assert [2 * 3 * (y - 7) for y in TREES['loam']] == [-12, -6, 0, 6, 12]
    # standard deviations do not add
    assert round(4.5 ** .5, 2) == 2.12 and round(4.5 ** .5 + 1, 2) == 3.12
    # the rake or the saw
    assert var([y for s in SOILS for y in raked()[s]]) == 1
    assert var([G[s] for s in SOILS for _ in TREES[s]]) == F(9, 2)
    assert between / var(ALL) == F(9, 11) and round(9 / 11, 2) == .82
    # the old trees: a word that makes the guess less certain
    old, young = [0, 10], [5] * 18
    assert var(old + young) == F(5, 2) and var(old) == 25 and var(young) == 0 and mean(old) == mean(young) == 5
    assert F(2, 20) * var(old) + F(18, 20) * var(young) == F(5, 2)
    # schools: 100 = 10 + 90, a spread of 10 marks falls to about 9.5
    assert round(90 ** .5, 1) == 9.5
    # think about it: dogs and cats, weights 1/2 each
    assert var([2, 4, 10, 12]) == 17 == var([2, 4]) + 16 and mean([2, 4]) == 3 and mean([10, 12]) == 11
    print('8.4: all right')
