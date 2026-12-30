"""The numbers of the workshop of G1 10: sugar lumps on squared paper, the ruler of the kitchen, two corridors of lamps, the puzzles, the last walk."""
from fractions import Fraction as F
from itertools import combinations, product
from math import isqrt

RULERS = dict(postman=lambda x, y: abs(x) + abs(y), crow=lambda x, y: (x * x + y * y) ** .5, crane=lambda x, y: max(abs(x), abs(y)))
# three questions with marks from 0 to 1: is it white, is it fine, is it sweet
THINGS = dict(salt=(F(1), F(1, 2), F(0)), sugar=(F(1), F(1, 2), F(1)), flour=(F(1), F(1), F(0)), lentils=(F(0), F(0), F(0)))


def lumps(who, r):
    """The crossings of the squared paper that are at most r away from the middle."""
    return [(x, y) for x in range(-r, r + 1) for y in range(-r, r + 1) if RULERS[who](x, y) <= r + 1e-12]


def kitchen(a, b, order=(0, 1, 2)):
    """The distance of two things. order says which question comes first, second, third."""
    return sum(F(1, 2 ** (k + 1)) * abs(THINGS[a][q] - THINGS[b][q]) for k, q in enumerate(order))


def corridor(wrong, rest):
    """The distance of the two corridors: wrong is a set of rooms from 1 to 8, rest says whether all lamps after the eighth are wrong."""
    return sum((F(1, 2 ** n) for n in wrong), F(0)) + (F(1, 2 ** 8) if rest else 0)


def walk(k):
    """The walk 1, 1.4, 1.41, 1.414, ...: the largest number with k decimals whose square is not more than 2."""
    return F(isqrt(2 * 100 ** k), 10 ** k)


if __name__ == '__main__':
    assert [len(lumps(w, 3)) for w in RULERS] == [25, 29, 49] and [len(lumps(w, 10)) for w in RULERS] == [221, 317, 441]
    assert set(lumps('postman', 3)) < set(lumps('crow', 3)) < set(lumps('crane', 3)) < set(lumps('postman', 6)) and len(lumps('postman', 6)) == 85
    table = [str(kitchen(a, b)) for a, b in combinations(THINGS, 2)]
    assert list(THINGS) == ['salt', 'sugar', 'flour', 'lentils'] and table == ['1/8', '1/8', '5/8', '1/4', '3/4', '3/4']
    assert kitchen('salt', 'sugar', (0, 1)) == 0 and kitchen('salt', 'sugar', (2, 0, 1)) == F(1, 2)
    assert all(kitchen(a, c, o) <= kitchen(a, b, o) + kitchen(b, c, o) for a, b, c in product(THINGS, repeat=3) for o in ((0, 1, 2), (2, 0, 1)))
    # two corridors: which lamps must be right, if the distance is to be smaller than 1/4
    good = [(set(w), rest) for k in range(9) for w in combinations(range(1, 9), k) for rest in (False, True) if corridor(w, rest) < F(1, 4)]
    assert all(not w & {1, 2} and (len(w) < 6 or not rest) for w, rest in good)
    assert min(8 - len(w) for w, rest in good if rest) == 3 and corridor({3, 4, 5, 6, 7}, True) == F(63, 256)
    assert corridor(range(3, 9), True) == F(1, 4) == corridor({2}, False) and corridor(range(1, 9), True) == 1 and corridor(range(2, 9), True) == F(1, 2)
    assert corridor({4, 5, 6, 7, 8}, True) == F(1, 8) and corridor({2, 3, 5, 6, 7}, True) == F(111, 256)
    # puzzles
    assert [RULERS[w](6, 8) for w in ('crow', 'postman', 'crane')] == [10, 14, 8]
    assert (0 - 2) ** 2 > (0 - 1) ** 2 + (1 - 2) ** 2
    signs = [sum(F(b, 2 ** (k + 1)) for k, b in enumerate(bits)) for bits in product((0, 1), repeat=3) if any(bits)]
    assert min(signs) == F(1, 8) and max(signs) == F(7, 8) and 2 ** 2 < 8 == 2 ** 3
    assert [n for n in range(-9, 9) if n < 2.5 < n + 2] == [1, 2] and [n for n in range(-9, 9) if n < 2 < n + 2] == [1]
    assert max(sum(n < x / 10 + .5 and x / 10 - .5 < n + 2 for n in range(-9, 9)) for x in range(-40, 41)) == 3
    assert min(n for n in range(1, 999) if F(2, n) < F(1, 100)) == 201
    # the last walk: the steps get shorter, and no fraction is the end, because no fraction has the square 2
    steps = [walk(k) for k in range(8)]
    assert [float(v) for v in steps[:5]] == [1, 1.4, 1.41, 1.414, 1.4142]
    assert [float(b - a) for a, b in zip(steps[:4], steps[1:5], strict=True)] == [.4, .01, .004, .0002]
    assert all(v * v < 2 < (v + F(1, 10 ** k)) ** 2 for k, v in enumerate(steps))
    assert not any(p * p == 2 * q * q for q in range(1, 500) for p in range(1, 750))
    print('ok')
