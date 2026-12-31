"""The numbers of the workshop of P1 9: pairs of dice from eight cards, twenty families of beans, a calculator, and eight puzzles."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, exp, sqrt
from random import Random

CARDS = ((1, 1), (1, 1, 1), (1, -1, 1))  # 1 + s, 1 + s + s^2, 1 - s + s^2
QUINCE = (F(1, 4), F(1, 4), F(1, 2))
FAMILIES, SEED, MANY = 20, 4, 10


def times(*polys):
    out = [1]
    for p in polys:
        new = [0] * (len(out) + len(p) - 1)
        for i, a in enumerate(out):
            for j, b in enumerate(p):
                new[i + j] += a * b
        out = new
    return out


def die(share):
    """The tickets on the pegs 0, 1, 2 ... of a die that has one card s and so many of the other three cards."""
    return times((0, 1), *(c for c, n in zip(CARDS, share, strict=True) for _ in range(n)))


def faces(tickets):
    return [k for k, n in enumerate(tickets) for _ in range(n)]


def sharings():
    """All ways to share the six free cards, each pair of heaps once: (die 1, die 2)."""
    for one in product(range(3), repeat=3):
        two = tuple(2 - n for n in one)
        if one <= two:
            yield die(one), die(two)


def value(p, s):
    return sum(c * s ** k for k, c in enumerate(p))


def evening(seed=SEED):
    """For each family the number of names on each page; a family with more than MANY names is not followed further."""
    coin, out = Random(seed), []
    for _ in range(FAMILIES):
        pages = [1]
        while 0 < pages[-1] <= MANY:
            kids = 0
            for _ in range(pages[-1]):
                a, b = coin.random() < .5, coin.random() < .5
                kids += 2 if a != b else 0 if a else 1
            pages.append(kids)
        out.append(pages)
    return out


def ended(page, seed=SEED):
    return sum(0 in pages[:page + 1] for pages in evening(seed))


def expected(page):
    q = F(0)
    for _ in range(page):
        q = value(QUINCE, q)
    return FAMILIES * q


if __name__ == '__main__':
    usual = Counter(a + b for a, b in product(range(1, 7), repeat=2))
    good = [(one, two) for one, two in sharings() if min(one) >= 0 and min(two) >= 0]
    assert len(list(sharings())) == 14 and len(good) == 10
    for one, two in good:  # the second way: count the pairs of faces
        assert Counter(a + b for a, b in product(faces(one), faces(two))) == usual and sum(one) * sum(two) == 36
    sizes = Counter(tuple(sorted((sum(a), sum(b)))) for a, b in good)
    assert sizes == {(1, 36): 1, (2, 18): 2, (3, 12): 2, (4, 9): 3, (6, 6): 2}
    assert {tuple(faces(a if sum(a) == 4 else b)) for a, b in good if 4 in (sum(a), sum(b))} == {(1, 4, 4, 7), (1, 2, 4, 5), (1, 2, 2, 3)}
    assert faces(die((2, 0, 0))) == [1, 2, 2, 3] and faces(die((0, 2, 2))) == [1, 3, 3, 5, 5, 5, 7, 7, 9]
    assert faces(die((2, 0, 1))) == [1, 2, 4, 5] and faces(die((0, 2, 1))) == [1, 2, 3, 3, 4, 5, 5, 6, 7]
    assert faces(die((2, 0, 2))) == [1, 4, 4, 7] and faces(die((0, 2, 0))) == [1, 2, 2, 3, 3, 3, 4, 4, 5]
    assert faces(die((1, 0, 1))) == [1, 4] and faces(die((1, 2, 1))) == [1, 2, 2, 3, 3, 3, 4, 4, 4, 5, 5, 5, 6, 6, 6, 7, 7, 8]
    assert faces(die((0, 1, 0))) == [1, 2, 3] and faces(die((2, 1, 2))) == [1, 2, 3, 4, 4, 5, 5, 6, 6, 7, 8, 9]
    assert faces(die((0, 1, 1))) == [1, 3, 5] and faces(die((2, 1, 1))) == [1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6, 7]
    # the two examples of the text
    assert die((1, 0, 0)) == [0, 1, 1] and die((1, 2, 2)) == [0, 1, 1, 2, 2, 3, 3, 2, 2, 1, 1]
    assert die((1, 0, 2)) == [0, 1, -1, 1, 1, -1, 1] and die((1, 1, 0)) == [0, 1, 2, 2, 1]
    assert die((0, 0, 1)) == [0, 1, -1, 1]
    # the families
    assert [round(float(expected(r)), 1) for r in range(1, 7)] == [5, 6.9, 7.9, 8.5, 9, 9.2] and [ended(r) for r in range(1, 7)] == [5, 7, 8, 10, 10, 11]
    assert ended(99) == 11 and FAMILIES * F(1, 2) == 10 and F(1, 2) ** 11 < F(1, 2000) and sqrt(20 * .25) < 2.3
    many = [ended(99, seed) for seed in range(1, 12)]
    assert min(many) == 5 and max(many) == 15 and many[SEED - 1] == 11
    # the ending is none : two, whatever the share with one child is
    for a, c in product(range(1, 20), repeat=2):
        p = (F(a, 20), 1 - F(a + c, 20), F(c, 20))
        if a + c <= 20:
            q = 0.
            for _ in range(4000):
                q = value([float(v) for v in p], q)
            assert abs(q - min(1, a / c)) < 1e-2
    assert [(a, 3 * a) for a in range(1, 21) if 4 * a <= 20] == [(1, 3), (2, 6), (3, 9), (4, 12), (5, 15)]
    # the calculator
    assert [101 ** n for n in (2, 3, 4, 5)] == [10201, 1030301, 104060401, 10510100501] and 11 ** 5 == 161051 and 11 ** 4 == 14641
    assert [comb(5, k) for k in range(6)] == [1, 5, 10, 10, 5, 1]
    hidden = Counter(a + b for a, b in product((1, 1, 2), (1, 2, 2, 4)))
    assert [hidden[k] for k in range(2, 7)] == [2, 5, 2, 2, 1] and 12252 == 12 * 1021
    # puzzles 3 and 4
    umbrellas = (F(1, 5), F(2, 5), F(1, 10), F(3, 10))
    assert value(umbrellas, -1) == F(-2, 5) and (1 + value(umbrellas, -1)) / 2 == F(3, 10) == umbrellas[0] + umbrellas[2]
    assert sum(comb(100, k) for k in range(0, 101, 2)) * 2 == 2 ** 100
    assert sum(F(1, 6) * F(1, 2) ** k for k in range(1, 7)) == F(21, 128) and round(21 / 128, 2) == .16
    assert sum(F(1, 6) * F(1, 2) ** k * comb(k, h) * h for k in range(1, 7) for h in range(k + 1)) == F(7, 4)
    # puzzles 5 to 8
    assert round(.9 ** 10, 2) == .35 and .005 < .9 ** 50 < .0052
    table = {-1: F(1, 2), 0: F(1, 4), 2: F(1, 4)}
    assert sum(table.values()) == 1 and sum(x * p for x, p in table.items()) == 0 and sum(x * x * p for x, p in table.items()) == F(3, 2)
    assert abs(exp((2 * .3) ** 2 / 2) - exp(2 * .3 ** 2)) < 1e-12 and 4 * 4 == 16
    assert round(2 ** 20 / 3 ** 15, 3) == .073 and F(5, 25) == F(1, 5) and round(sum(comb(20, k) for k in range(15, 21)) / 2 ** 20, 3) == .021
    assert round(.877 ** 20, 3) == .072
