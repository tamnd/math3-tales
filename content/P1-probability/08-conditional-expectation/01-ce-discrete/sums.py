"""The numbers of P1 8.1: twenty apple trees on three soils, one mean for each soil, and the mean of all."""
from fractions import Fraction as F

SOILS = ('sand', 'clay', 'loam')
TREES = {'sand': (1, 1, 2, 2, 2, 2, 2, 2, 2, 4), 'clay': (4, 4, 5, 6, 6), 'loam': (5, 6, 7, 8, 9)}
ALL = [y for s in SOILS for y in TREES[s]]
VALUES = range(1, 10)


def mean(ys):
    return F(sum(ys), len(ys))


def count(soil, y):
    return TREES[soil].count(y)


def share(soil):
    return F(len(TREES[soil]), len(ALL))


def chance(y, soil):
    """The chance of y baskets, if the soil is known: a cell divided by the sum of its row."""
    return F(count(soil, y), len(TREES[soil]))


G = {s: mean(TREES[s]) for s in SOILS}

if __name__ == '__main__':
    assert len(ALL) == 20 and sum(ALL) == 80 and mean(ALL) == 4
    assert G == {'sand': 2, 'clay': 5, 'loam': 7}
    assert [sum(TREES[s]) for s in SOILS] == [20, 25, 35]
    # the second way to the mean of a soil: baskets times chances
    assert all(sum(y * chance(y, s) for y in VALUES) == G[s] for s in SOILS)
    assert all(sum(chance(y, s) for y in VALUES) == 1 for s in SOILS)
    # the mean of the three means is wrong, and with the shares as weights it is right
    assert round(float(sum(G.values()) / 3), 2) == 4.67
    assert sum(share(s) * G[s] for s in SOILS) == 1 + F(5, 4) + F(7, 4) == 4
    # down a column the chances do not add up to 1, and the other question has another answer
    assert sum(chance(5, s) for s in SOILS) == F(2, 5)
    four = [count(s, 4) for s in SOILS]
    assert four == [1, 2, 0] and chance(4, 'sand') == F(1, 10) and F(four[0], sum(four)) == F(1, 3)
    assert [sum(count(s, y) for s in SOILS) for y in VALUES] == [2, 7, 0, 3, 2, 3, 1, 1, 1]
    # ten more trees on the sand
    assert round(float(F(80 + 10 * 2, 30)), 2) == 3.33
    # think about it
    assert F(12 * 3 + 4 * 7, 16) == 4 and F(3 + 7, 2) == 5
    print('8.1: all right')
