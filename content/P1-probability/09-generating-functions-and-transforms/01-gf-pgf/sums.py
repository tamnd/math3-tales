"""The numbers of P1 9.1: the umbrellas, their generating function, and the pulls at the cupboard."""
from fractions import Fraction as F

UMBRELLAS = [F(2, 10), F(4, 10), F(1, 10), F(3, 10)]  # the chance of 0, 1, 2, 3 umbrellas on one day


def value(p, s):
    return sum(c * s ** k for k, c in enumerate(p))


def slope(p, s):
    return sum(k * c * s ** (k - 1) for k, c in enumerate(p) if k)


def bend(p, s):
    return sum(k * (k - 1) * c * s ** (k - 2) for k, c in enumerate(p) if k > 1)


def mean(p):
    return sum(k * c for k, c in enumerate(p))


def variance(p):
    return sum((k - mean(p)) ** 2 * c for k, c in enumerate(p))


def door(s):
    """The function of the number of pulls until the sum is 7, in its short form."""
    return s / (6 - 5 * s)


def tickets(p):
    """Take the tickets off again: the value at 0, then the rest divided by s."""
    out, rest = [], list(p)
    while rest:
        out.append(value(rest, 0))
        rest = rest[1:]
    return out


if __name__ == '__main__':
    p = UMBRELLAS
    assert value(p, 1) == 1 and value(p, 0) == F(1, 5)
    assert value(p, F(1, 10)) == F(2413, 10000) and value(p, F(1, 2)) == F(4625, 10000)
    assert slope(p, 1) == mean(p) == F(3, 2)
    assert [k * c for k, c in enumerate(p)] == [0, F(4, 10), F(2, 10), F(9, 10)]
    assert bend(p, 1) == 2 and bend(p, 1) + mean(p) - mean(p) ** 2 == variance(p) == F(5, 4)
    assert tickets(p) == p
    pulls = [F(1, 6) * F(5, 6) ** (k - 1) for k in range(1, 400)]
    assert pulls[1] == F(5, 36) and pulls[2] == F(25, 216)
    for s in (F(1, 2), F(9, 10), F(1)):
        assert abs(sum(c * s ** k for k, c in enumerate(pulls, 1)) - door(s)) < F(1, 10 ** 20)
    assert door(F(1)) == 1
    h = F(1, 10 ** 9)
    assert abs((door(1 + h) - door(1 - h)) / (2 * h) - 6) < F(1, 10 ** 6)
    assert abs(sum(k * c for k, c in enumerate(pulls, 1)) - 6) < F(1, 10 ** 20)
    # question 2: another table with the same mean
    other = [F(0), F(5, 10), F(5, 10)]
    assert mean(other) == mean(p) and value(other, F(1, 2)) == F(375, 1000) != value(p, F(1, 2))
    # question 3: a formula with the value 1 at 1 that is no table
    wrong = [F(1), F(1, 2), F(-1, 2)]
    assert value(wrong, 1) == 1 and min(wrong) < 0
    # question 1
    assert value([F(1, 8), F(3, 8), F(3, 8), F(1, 8)], F(2)) == F(27, 8)
