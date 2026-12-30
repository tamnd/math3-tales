"""The numbers of tale 7.5. Lake Road is the interval from 0 to 1, with 0 and without 1. A shade is 0 for black and 1 for white."""
from math import cos, pi, sin

PLACES = [0, 1 / 8, 1 / 4, 3 / 8, 1 / 2, 5 / 8, 3 / 4, 7 / 8, .99]
RUN = [.9, .99, .999]  # houses that go to the end of the street
BEACH = [(0, .25), (.3, .1), (.6, .2)]  # places above the beach, seen from the beach house at 0


def one(t):
    return (1 + cos(2 * pi * t)) / 2


def two(t):
    return (1 + sin(2 * pi * t)) / 2


def three(t):
    return min(1, 2 * t)


def grey(t):
    return one(t), two(t), three(t)


def tangent(u, v, a=0):
    """The radius of the circle that touches the beach (the line v = 0) at a and goes through (u, v), but never more than 1."""
    if v == 0:
        return 0 if u == a else 1
    return min(1, ((u - a) ** 2 + v ** 2) / (2 * v))


if __name__ == '__main__':
    r = [[round(g, 2) for g in grey(t)] for t in PLACES]
    assert r == [[1, .5, 0], [.85, .85, .25], [.5, 1, .5], [.15, .85, .75], [0, .5, 1], [.15, .15, 1], [.5, 0, 1], [.85, .15, 1], [1, .47, 1]]
    # with one painting t and 1 - t have the same shade, with two paintings all lists differ
    grid = [k / 1000 for k in range(1000)]
    assert all(abs(one(t) - one(1 - t)) < 1e-12 for t in grid)
    assert len({(round(one(t), 9), round(two(t), 9)) for t in grid}) == 1000
    # the lists of the houses near the end go to the list of the gatehouse, but the third shade stays 1
    assert [[round(g, 3) for g in grey(t)] for t in RUN] == [[.905, .206, 1], [.999, .469, 1], [1, .497, 1]]
    assert max(abs(one(.999) - one(0)), abs(two(.999) - two(0))) < .004
    # the third shade is below 1/2 only on the first quarter of the street
    assert all((three(t) < .5) == (t < .25) for t in grid)
    # the letter: black, middle grey, white
    assert [t for t in grid if max(abs(a - b) for a, b in zip(grey(t), (0, .5, 1), strict=True)) < 1e-9] == [.5]
    # the beach (handbook: the Moore plane is completely regular, but not normal, 06 and exr:ury-moore-cr)
    assert [round(tangent(*p), 3) for p in BEACH] == [.125, .5, 1]
    # why the beach painting has no edge at another beach house: in its room of radius q at a, all circles are larger than 1
    for a in (.5, 1, 3):
        q = a * a / 100
        room = [(a + q * m / 20, q + q * k / 20) for m in range(-20, 21) for k in range(-20, 21) if 0 < m * m + k * k < 400]
        assert all((u * u + v * v) / (2 * v) > 1 for u, v in room if v > 0)
    # question 1: painting 3 is below 1/3 for t < 1/6 and above 2/3 for t > 1/3
    assert all((three(t) < 1 / 3) == (t < 1 / 6) or abs(t - 1 / 6) < 1e-9 for t in grid)
    assert all((three(t) > 2 / 3) == (t > 1 / 3) for t in grid)
    # question 2: the mean of the paintings 1 and 2
    assert (one(0) + two(0)) / 2 == .75 and round((one(.99) + two(.99)) / 2, 2) == .73
    # not checked by a program, handbook 05-ury-completely-regular: prop:ury-hierarchy and thm:ury-cube-embedding, and Hewitt's space
    print('ok')
