"""The numbers of the workshop of A2 Chapter 14: the six loads, two turns of baking paper, and beans with two dice."""
from fractions import Fraction as F
from itertools import permutations, product

LOADS, WHEEL = (1170, 14, 14, 4, 4, 4), 1170


def fl(x):
    """The engine with three digits for whole numbers: a tie goes up."""
    unit = 1
    while x >= 1000 * unit:
        unit *= 10
    return (2 * x + unit) // (2 * unit) * unit


def windows(order):
    total, seen = 0, []
    for load in order:
        total = fl(total + load)
        seen.append(total)
    return seen


PLATE, TURN = ((3, 1), (4, 3)), (F(3, 5), F(4, 5))


def turned(p, c, s):
    """The point p after a turn with the clock, which takes (c, s) to (1, 0)."""
    return c * p[0] + s * p[1], c * p[1] - s * p[0]


def qr_round(plate):
    """The columns are turned, then the rows of what has come out."""
    (a, b), (c, d) = plate
    size = (a * a + c * c) ** .5
    cs, sn = a / size, c / size
    (r11, r21), (r12, r22) = turned((a, c), cs, sn), turned((b, d), cs, sn)
    return turned((r11, r12), cs, sn), turned((r21, r22), cs, sn)


if __name__ == '__main__':
    place = {}
    for order in set(permutations(LOADS)):
        place.setdefault(order.index(WHEEL) + 1, []).append(windows(order)[-1])
    assert sum(LOADS) == 1210 and sum(map(len, place.values())) == 60
    assert {k: set(v) for k, v in place.items()} == {1: {1190}, 2: {1190}, 3: {1200}, 4: {1200}, 5: {1210}, 6: {1210}}
    assert windows(LOADS) == [1170, 1180, 1190, 1190, 1190, 1190] and windows(LOADS[::-1]) == [4, 8, 12, 26, 40, 1210]
    # the baking paper
    assert [turned(p, *TURN) for p in ((3, 4), (1, 3), (5, 3), (0, 1))] == [(5, 0), (3, 1), (F(27, 5), F(-11, 5)), (F(4, 5), F(3, 5))]
    plate, corners = PLATE, []
    for _ in range(5):
        corners.append(plate[1][0])
        plate = qr_round(plate)
    assert [round(c, 3) for c in corners] == [4, .8, .134, .026, .005]
    assert all((3 - t) ** 2 - 4 == 0 for t in (1, 5))
    # the beans: one cup has a white bean too many in each spoon, the other one too few
    throws = list(product(range(1, 7), repeat=2))
    assert len(throws) == 36 and sum(a == b for a, b in throws) == 6
    a, b = 4, 2
    assert (3 * a + b, a + b) == (14, 6) and 14 - 2 * 6 == a - b == 2
    # the puzzles
    assert len({fl(x) for x in range(100, 1000)}) == 900 == len({fl(x) for x in range(1000, 9995)})
    assert fl(4 + 1000) - 1000 == 0 and round(1 / .333, 3) == 3.003
    assert all(t * t == 9 * t - 14 for t in (2, 7))
    shifted = qr_round(((-1, 1), (1, -1)))
    assert [[round(x, 9) + 0 for x in row] for row in shifted] == [[-2, 0], [0, 0]]
    assert 6 ** 7 < 10 ** 6 < 6 ** 8 and 6 ** 8 == 1679616
