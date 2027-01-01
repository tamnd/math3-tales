"""The numbers of A2 3.1: gauge 19 on the machine with two handles, its lines, and what is a gauge and what is not."""
from fractions import Fraction as Q

GAUGE = (1, 2)                                   # number 19 shows x + 2y
PUSHES = [(1, 0), (0, 1), (1, 1), (3, 0), (2, -1), (2, 2)]
SHOWN = [1, 2, 3, 3, 0, 6]
BASKET, PRICES, BILL = (2, 3), (4, 5), 23        # kilos of apples and of plums, crowns for a kilo


def read(gauge, push):
    return sum(a * x for a, x in zip(gauge, push, strict=True))


def plus(u, v):
    return tuple(a + b for a, b in zip(u, v, strict=True))


def times(c, v):
    return tuple(c * a for a in v)


def value(recipe, t):                            # recipe (a, b, c) is a + bt + ct^2
    return sum(a * t ** k for k, a in enumerate(recipe))


def area(recipe):                                # from 0 to 1
    return sum(Q(a, k + 1) for k, a in enumerate(recipe))


if __name__ == '__main__':
    assert [read(GAUGE, v) for v in PUSHES] == SHOWN
    small = range(-4, 5)
    # fair to sums and multiples, for all small pushes; known by the two handles alone
    for x in small:
        for y in small:
            assert read(GAUGE, (x, y)) == x * read(GAUGE, (1, 0)) + y * read(GAUGE, (0, 1))
            for u in PUSHES:
                assert read(GAUGE, plus(u, (x, y))) == read(GAUGE, u) + read(GAUGE, (x, y))
    assert plus((1, 1), (2, -1)) == (3, 0) and read(GAUGE, (3, 0)) == 3 + 0
    # the pushes with reading 0 are the multiples of (2, -1); two pushes on one line differ by such a push
    assert all((read(GAUGE, (x, y)) == 0) == ((x, y) == times(-y, (2, -1))) for x in small for y in small)
    # half notches on the right handle: the push (x, y) is written (x, 2y), and the gauge has the numbers (1, 1)
    assert all(read((1, 1), (x, 2 * y)) == read(GAUGE, (x, y)) for x in small for y in small)
    assert read((1, 1), (1, 2)) == 3 and read((1, 4), (1, 2)) == 9
    # basket and prices, then in grams
    assert read(PRICES, BASKET) == BILL and BILL == 8 + 15
    grams, per_gram = times(1000, BASKET), times(Q(1, 1000), PRICES)
    assert grams == (2000, 3000) and per_gram == (Q('0.004'), Q('0.005')) and read(per_gram, grams) == BILL
    # adding and doubling gauges
    left, right = (1, 0), (0, 1)
    assert plus(left, times(2, right)) == GAUGE and read(plus(left, right), (1, 1)) == 2
    assert all(read(plus(left, right), p) == 1 for p in ((0, 1), (1, 0), (2, -1)))
    assert read(times(2, GAUGE), (1, 1)) == 6
    # not gauges: x + 1 shows 1 for no push; xy grows four times
    assert 0 + 1 == 1 and 1 * 1 == 1 and 2 * 2 == 4
    # other spaces: 1 + 3t + 2t^2 and t
    p, q = (1, 3, 2), (0, 1, 0)
    assert value(p, 2) == 15 and value(q, 2) == 2 and value(plus(p, q), 2) == 17
    assert area(p) == 1 + Q(3, 2) + Q(2, 3) and area(plus(p, q)) == area(p) + area(q)
    assert value(times(2, p), 0) ** 2 == 4 and value(p, 0) ** 2 == 1
    # the plate (1 2 / 3 4) and twice this plate: trace doubles, determinant grows four times
    assert 1 + 4 == 5 and 2 + 8 == 10 and 1 * 4 - 2 * 3 == -2 and 2 * 8 - 4 * 6 == -8
    # each reading c is reached, by c/3 times the push (1, 1)
    assert all(read(GAUGE, times(Q(c, 3), (1, 1))) == c for c in range(-20, 21))
    # x + 2y = 3 and x - y = 0 meet in one push
    assert [(x, y) for x in small for y in small if x + 2 * y == 3 and x - y == 0] == [(1, 1)]
    print('ok')
