"""The numbers of tale 4.1: three cuts through the plaster mountain at the hut, the wheel of directions, and a box."""
import os
import sys
from fractions import Fraction as F
from math import hypot, sqrt

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from mountain import arrow, height

STEPS = [F(1), F(1, 2), F(1, 10), F(1, 100)]
EAST = [(s, height(s, 0), height(s, 0) - 1200, (height(s, 0) - 1200) / s) for s in STEPS]
U = F(3, 5), F(4, 5)
THIRD = [(s, height(s * U[0], s * U[1]), (height(s * U[0], s * U[1]) - 1200) / s) for s in STEPS]
WHEEL = {'E': (1, 0), 'NE': (1, 1), 'N': (0, 1), 'NW': (-1, 1), 'W': (-1, 0), 'SW': (-1, -1), 'S': (0, -1), 'SE': (1, -1)}


def along(f, x, y, u, v, t):
    """The mean slope of f at (x, y) over the way t in the direction of the arrow (u, v), for one unit of way."""
    size = hypot(u, v)
    return (f(x + t * u / size, y + t * v / size) - f(x, y)) / t


SLOPES = {k: round(along(height, 0, 0, u, v, 1e-6)) for k, (u, v) in WHEEL.items()}


def box(x, y):
    """The volume of a box of the height x on a square with the side y."""
    return x * y * y


if __name__ == '__main__':
    assert [q[1] for q in EAST] == [1400, F('1337.5'), F('1229.9'), F('1202.9999')]
    assert [q[2] for q in EAST] == [200, F('137.5'), F('29.9'), F('2.9999')]
    assert [q[3] for q in EAST] == [200, 275, 299, F('299.99')]
    assert all(height(0, s) == height(s, 0) for s in STEPS)
    assert arrow(0, 0) == (300, 300) and arrow(1, 0) == (0, 300) and arrow(F(1, 2), 0) == (225, 300)
    assert abs(along(height, .5, 0, 1, 0, 1e-6) - 225) < .01 and abs(along(height, .5, 0, 0, 1, 1e-6) - 300) < .01
    # the third cut
    assert U[0] ** 2 + U[1] ** 2 == 1
    for s in (*STEPS, F(7, 3)):
        assert height(s * U[0], s * U[1]) == 1200 + 420 * s - F('72.8') * s ** 3
    assert U[0] ** 3 + U[1] ** 3 == F('0.728')
    assert THIRD[2][1:] == (F('1241.9272'), F('419.272')) and THIRD[3][1:] == (F('1204.1999272'), F('419.99272'))
    # no place of the map is higher than B or lower than C, and three other places are as high, three as low
    net = {(x, y): height(F(x, 20), F(y, 20)) for x in range(-40, 41) for y in range(-40, 41)}
    assert max(net.values()) == 1600 and min(net.values()) == 800
    assert {q for q, z in net.items() if z == 1600} == {(20, 20), (-40, -40), (-40, 20), (20, -40)}
    assert {q for q, z in net.items() if z == 800} == {(-20, -20), (40, 40), (40, -20), (-20, 40)}
    # Oliver: the step (3, 4) for each unit of his count
    assert all(height(3 * t, 4 * t) - 1200 == 2100 * t - 9100 * t ** 3 for t in STEPS)
    t = F(1, 10 ** 6)
    assert abs((height(3 * t, 4 * t) - 1200) / t - 2100) < F(1, 1000) and F(2100, 5) == 420
    assert F(3, 5) * 300 + F(4, 5) * 300 == 420
    assert SLOPES == {'E': 300, 'NE': 424, 'N': 300, 'NW': 0, 'W': -300, 'SW': -424, 'S': -300, 'SE': 0} and round(300 * sqrt(2)) == 424
    assert all(height(-s, s) == 1200 for s in STEPS)
    # the box
    assert box(2, 3) == 18
    assert box(F('2.1'), 3) == F('18.9') and box(F('2.01'), 3) == F('18.09')
    assert box(2, F('3.1')) == F('19.22') and box(2, F('3.01')) == F('18.1202')
    assert (box(2, F('3.1')) - 18) * 10 == F('12.2') and (box(2, F('3.01')) - 18) * 100 == F('12.02')
    assert abs(along(box, 2, 3, 3, 4, 1e-6) - 15) < 1e-4 and F(3, 5) * 9 + F(4, 5) * 12 == 15
    assert round(box(F('2.006'), F('3.008')), 4) == F('18.1504') and round((box(F('2.006'), F('3.008')) - 18) * 100, 2) == F('15.04')
    # the questions at the end: the north slope of the hill at (0, 1) and the slope to the east at (2, 0); x^2 + 3xy at (1, 2)
    assert arrow(0, 1) == (300, 0) and arrow(2, 0) == (-900, 300)
    assert abs(along(lambda a, b: a * a + 3 * a * b, 1, 2, 1, 0, 1e-7) - 8) < 1e-5 and abs(along(lambda a, b: a * a + 3 * a * b, 1, 2, 0, 1, 1e-7) - 3) < 1e-5
