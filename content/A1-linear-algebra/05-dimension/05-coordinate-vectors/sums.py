"""The numbers of A1 5.5: one house on two maps, two walks, and one polynomial with three addresses."""
from fractions import Fraction as F

C1, C2 = (1, 1), (2, -1)          # one block on each of the two slanted streets
HOUSE, SCHOOL = (4, 1), (3, 0)    # on the straight map
SLANTED = (2, 1)                  # the house on the slanted map
POLY = (3, 2, 1)                  # 3 + 2x + x^2
BASIS = ((1, F(-3, 2), F(1, 2)), (0, 2, -1), (0, F(-1, 2), F(1, 2)))  # each is 1 at one of the places 0, 1, 2 and 0 at the others


def place(a, b):
    """The place on the straight map that has the address (a, b) on the slanted map."""
    return a * C1[0] + b * C2[0], a * C1[1] + b * C2[1]


def address(x, y):
    """The address on the slanted map: a + 2b = x and a - b = y."""
    b = F(x - y, 3)
    return y + b, b


def value(p, x):
    return sum(c * x ** k for k, c in enumerate(p))


if __name__ == '__main__':
    assert place(*SLANTED) == HOUSE and address(*HOUSE) == SLANTED
    assert place(1, 2) == (5, -1)                              # the numbers in the wrong order
    assert all(place(*address(x, y)) == (x, y) for x in range(-6, 7) for y in range(-6, 7))
    # a right angle from the house to the first street gives another number
    assert F(HOUSE[0] * C1[0] + HOUSE[1] * C1[1], C1[0] ** 2 + C1[1] ** 2) == F(5, 2)
    # two walks one after the other
    assert address(*SCHOOL) == (1, 1) and address(4 + 3, 1 + 0) == (3, 2)
    # 3 + 2x + x^2 = 2 + (x + 1)^2, and its values at 0, 1, 2
    assert all(value(POLY, x) == 2 + (x + 1) ** 2 for x in range(-9, 10))
    values = [value(POLY, x) for x in (0, 1, 2)]
    assert values == [3, 6, 11]
    assert [[value(p, x) for x in (0, 1, 2)] for p in BASIS] == [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
    assert tuple(sum(v * p[k] for v, p in zip(values, BASIS, strict=True)) for k in range(3)) == POLY
    for x in range(-5, 6):
        assert [value(p, x) for p in BASIS] == [F((x - 1) * (x - 2), 2), -x * (x - 2), F(x * (x - 1), 2)]
    assert value(POLY, -1) == 2
    # three streets: the house has two addresses with e1, e2 and c1
    assert (4 * 1 + 0, 1) == HOUSE and (3 + 1, 0 + 1) == HOUSE
    print('ok')
