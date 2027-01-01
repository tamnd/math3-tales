"""The numbers of P1 8.5: five cards for a buyer who takes off the square of the miss, and the shadow of a list on the plane of the cards."""
from fractions import Fraction as F

TREES = {'sand': (1, 1, 2, 2, 2, 2, 2, 2, 2, 4), 'clay': (4, 4, 5, 6, 6), 'loam': (5, 6, 7, 8, 9)}
SOILS = tuple(TREES)
SHARE = {s: F(len(TREES[s]), 20) for s in SOILS}
BEST = (2, 5, 7)
CARDS = ((4, 4, 4), (3, 5, 8), (1, 6, 9), (2, 6, 7), (2, 5, 7))


def miss(card):
    """The mean square of the miss for one card, over the twenty trees."""
    return F(sum((y - c) ** 2 for s, c in zip(SOILS, card, strict=True) for y in TREES[s]), 20)


def extra(card):
    """The mean square of the distance from the card of the means."""
    return sum(SHARE[s] * (c - b) ** 2 for s, c, b in zip(SOILS, card, BEST, strict=True))


def loam(c):
    return F(sum((y - c) ** 2 for y in TREES['loam']), 5)


def dot(u, v):
    return sum(a * b for a, b in zip(u, v, strict=True))


def minus(u, v):
    return tuple(a - b for a, b in zip(u, v, strict=True))


if __name__ == '__main__':
    assert [miss(c) for c in CARDS] == [F(11, 2), F(7, 4), F(11, 4), F(5, 4), 1]
    assert [extra(c) for c in CARDS] == [F(9, 2), F(3, 4), F(7, 4), F(1, 4), 0] and all(miss(c) == 1 + extra(c) for c in CARDS)
    # the buyer pays 20 coins minus the square: with the guess 4 and nine baskets one owes him 5
    assert 20 - (9 - 4) ** 2 == -5
    assert [loam(c) for c in range(5, 10)] == [6, 3, 2, 3, 6] and all(loam(c) == 2 + (7 - c) ** 2 for c in range(20))
    # no card with halves is better
    halves = [F(k, 2) for k in range(20)]
    assert min(miss((a, b, c)) for a in halves for b in halves for c in halves) == 1
    # three trees: sand 1 and 3, clay 4
    trees, shadow, other = (1, 3, 4), (2, 2, 4), (1, 1, 5)
    rest = minus(trees, shadow)
    assert rest == (-1, 1, 0) and dot(rest, (1, 1, 0)) == dot(rest, (0, 0, 1)) == 0
    assert dot(minus(trees, other), minus(trees, other)) == 5 and dot(rest, rest) == 2 and dot(minus(shadow, other), minus(shadow, other)) == 3
    # twenty trees: the rest stands at a right angle to each card
    ys = [y for s in SOILS for y in TREES[s]]
    card = [b for s, b in zip(SOILS, BEST, strict=True) for _ in TREES[s]]
    rest = minus(ys, card)
    for s in SOILS:
        assert dot(rest, [int(t == s) for t in SOILS for _ in TREES[t]]) == 0
    four = [4] * 20
    assert [F(dot(v, v), 20) for v in (minus(ys, four), minus(card, four), rest)] == [F(11, 2), F(9, 2), 1]
    assert F(sum(card), 20) == 4
    # another way to pay: the size of the miss. For 1, 1, 10 the middle number beats the mean
    assert sum(abs(y - 4) for y in (1, 1, 10)) == 12 and sum(abs(y - 1) for y in (1, 1, 10)) == 9 and F(12, 3) == 4
    assert sum((y - 4) ** 2 for y in (1, 1, 10)) == 54 and sum((y - 1) ** 2 for y in (1, 1, 10)) == 81
    # a way along the floor has the form (s, s, t), and its products with the climb cancel
    assert all(dot((-1, 1, 0), (s, s, u)) == 0 for s in range(-5, 6) for u in range(-5, 6))
    # a card with a line for the tree beside the well
    rest_sand = TREES['sand'][:-1]
    assert sum(rest_sand) == 16 and F(16, 9) < 2
    better = F(sum((y - F(16, 9)) ** 2 for y in rest_sand) + 4 + 10, 20)
    assert round(float(better), 2) == .78
    # think about it
    assert F(sum((y - 5) ** 2 for y in (2, 4, 9)), 3) == F(26, 3) and F(sum((y - 6) ** 2 for y in (2, 4, 9)), 3) == F(29, 3)
    print('8.5: all right')
