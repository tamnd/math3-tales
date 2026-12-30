"""The numbers of tale 2.5. Places are in metres from the bank of the inn, minutes are counted from the first scream of a goose."""
from fractions import Fraction as F
from math import sin


def geese(n):
    return 20 - F(6, n)


def horns(n):
    return 20 + F(4, n)


def mail(n):
    return 20 + 3 * sin(n) / n


def lane(n):  # two outer boats at rest, 14 and 26, and a boat that jumps between them
    return 15 if n % 2 else 25


def small(n):
    return F(n, n * n + 1)


if __name__ == '__main__':
    ns = (1, 2, 5, 10, 40)
    assert [geese(n) for n in ns] == [14, 17, F(188, 10), F(194, 10), F(1985, 100)]
    assert [horns(n) for n in ns] == [24, 22, F(208, 10), F(204, 10), F(201, 10)]
    assert [horns(n) - geese(n) for n in ns] == [10, 5, 2, 1, F(1, 4)]
    assert all(geese(n) < mail(n) < horns(n) for n in range(1, 5000))
    assert all(horns(n) - geese(n) == F(10, n) for n in range(1, 500))
    # nearness of half a metre
    assert geese(12) == F(39, 2) and all(geese(n) > F(39, 2) for n in range(13, 500))
    assert horns(8) == F(41, 2) and all(horns(n) < F(41, 2) for n in range(9, 500))
    assert [round(mail(n), 2) for n in ns] == [22.52, 21.36, 19.42, 19.84, 20.06]
    # the ugly fraction and its neighbour
    assert [small(n) for n in (1, 2, 3, 10)] == [F(1, 2), F(2, 5), F(3, 10), F(10, 101)]
    assert all(0 < small(n) < F(1, n) for n in range(1, 500))
    # question 1
    assert not F(1, 100) < F(1, 100) and F(1, 101) < F(1, 100)
    # the note on Archimedes
    assert F(22, 7) - F(223, 71) == F(1, 497)
    print('ok')
