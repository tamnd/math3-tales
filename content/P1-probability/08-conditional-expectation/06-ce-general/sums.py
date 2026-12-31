"""The numbers of P1 8.6: a rain barrel with a window in its upper half, the eight questions of the orchard, and two ways to shrink to a string."""
from fractions import Fraction as F
from itertools import product

TREES = {'sand': (1, 1, 2, 2, 2, 2, 2, 2, 2, 4), 'clay': (4, 4, 5, 6, 6), 'loam': (5, 6, 7, 8, 9)}
SOILS = tuple(TREES)
CARD = (2, 5, 7)
QUESTIONS = sorted(product((0, 1), repeat=3), key=lambda q: (sum(q), [-x for x in q]))


def baskets(q):
    """All baskets of the trees for which the answer is yes."""
    return sum(sum(TREES[s]) for s, yes in zip(SOILS, q, strict=True) if yes)


def promised(card, q):
    return sum(c * len(TREES[s]) for s, c, yes in zip(SOILS, card, q, strict=True) if yes)


def water(a, b):
    """The mean of the level when only the mornings with a level between a and b count. All levels from 0 to 100 are equally likely."""
    return F(b - a, 100) * F(a + b, 2)


def listed(a, b, empty):
    """The same for the list, which has the number `empty` for each level below 50."""
    low, high = min(max(a, 0), 50), min(b, 50)
    return F(high - low, 100) * empty + (water(max(a, 50), b) if b > 50 else 0)


def wedge(e):
    """The mean distance from the left side for the places of the square whose direction lies between the slopes 1 - e and 1/(1 - e)."""
    below = (F(2, 3), F(2, 3) * (1 - e / 2))                           # the part under the string: the mean of x and the mean of y
    return sum(below) / 2                                              # the part over it is its mirror picture


if __name__ == '__main__':
    assert water(0, 50) == listed(0, 50, 25) == F(25, 2) and listed(0, 50, 50) == 25
    assert water(50, 100) == listed(50, 100, 25) == listed(50, 100, 50) == F(75, 2)
    assert water(80, 100) == listed(80, 100, 25) == listed(80, 100, 50) == 18
    assert water(0, 100) == listed(0, 100, 25) == 50 and listed(0, 100, 50) == F(125, 2)
    assert water(0, 10) == F(1, 2) and listed(0, 10, 25) == F(5, 2)      # a question that the window does not answer
    assert len(QUESTIONS) == 8 and [baskets(q) for q in QUESTIONS] == [0, 20, 25, 35, 45, 55, 60, 80]
    assert all(baskets(q) == promised(CARD, q) for q in QUESTIONS)
    single = [(1, 1, 1), (1, 0, 0), (0, 1, 0), (0, 0, 1)]
    assert [promised((4, 4, 4), q) for q in single] == [80, 40, 20, 20]
    assert [promised((3, 3, 7), q) for q in single] == [80, 30, 15, 35]
    assert F(baskets((0, 1, 1)), 10) == 6
    # the string: the wedge goes to 2/3, the even strip has the middle 1/2 for each width
    assert wedge(F(1, 10)) == F(13, 20) and abs(wedge(F(1, 10**6)) - F(2, 3)) < F(1, 10**6)
    # Think about it: the window in the lower half, and a die seen as small or large
    assert water(50, 100) / F(1, 2) == 75
    assert [F(sum(v), 2) for v in ((1, 2), (3, 4), (5, 6))] == [F(3, 2), F(7, 2), F(11, 2)]
    print('all right')
