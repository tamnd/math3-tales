"""The numbers of tale 2.2. Places and distances are in metres."""
from fractions import Fraction as F
from math import floor

PLACE = 20
THINGS = (('metres', F(5)), ('boot', F(3, 10)), ('spoon', F(4, 100)), ('hair', F(1, 10000)))


def lamp(n):
    return 20 + F(20, n)


def day(near):
    """The first day from which 20/n is less than near: the first whole number above 20/near."""
    return floor(20 / near) + 1


def crooked(n):
    return F(30 * n + 10, n + 2)


def jump(n):
    return 20 + 8 * (-1) ** n


if __name__ == '__main__':
    assert [day(near) for _, near in THINGS] == [5, 67, 501, 200001]
    assert day(F(2)) == 11 and day(F(1)) == 21
    for near in (F(5), F(2), F(1), F(3, 10), F(4, 100)):
        first = day(near)
        assert lamp(first - 1) - PLACE >= near and all(lamp(n) - PLACE < near for n in range(first, first + 500))
    assert 547 < 200001 / 365.25 < 548
    # the crooked row: the distance to 30 is 50/(n + 2), which is less than 50/n
    assert [round(float(crooked(n)), 1) for n in (1, 2, 3, 8, 48)] == [13.3, 17.5, 20, 25, 29]
    assert all(30 - crooked(n) == F(50, n + 2) < F(50, n) for n in range(1, 999))
    assert crooked(48) == 29 and 30 - crooked(49) == F(50, 51) < 1
    # the jumping row: no place is nearer than 8 metres to both lamps
    assert min(max(abs(12 - F(k, 10)), abs(28 - F(k, 10))) for k in range(0, 500)) == 8
    # the wrong side of the card
    assert lamp(1000) - PLACE == F(2, 100) and lamp(1000000) - PLACE == F(2, 100000)
    print('ok')
