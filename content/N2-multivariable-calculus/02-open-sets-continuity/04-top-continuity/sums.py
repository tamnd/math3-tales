"""The numbers of N2 2.4: the old wall behind the house, the straight ways to the post, the way of the goat, and the ground before the house."""
from fractions import Fraction as F
from math import cos, hypot, pi, sin


def wall(x, y):
    """The height of the ground behind the house. The post itself is at the height 0."""
    return x * y ** 2 / (x ** 2 + y ** 4) if (x, y) != (0, 0) else 0


def front(x, y):
    """The height of the ground before the house."""
    return x ** 2 * y / (x ** 2 + y ** 2) if (x, y) != (0, 0) else 0


def straight(m, x):
    return m ** 2 * x / (1 + m ** 4 * x ** 2)


STEPS = [F(1), F(1, 10), F(1, 100), F(1, 1000), F(1, 10000)]
OLIVER = {m: [float(wall(x, m * x)) for x in STEPS] for m in (1, 2, 10)}
GOAT = [(F(4), F(2)), (F(1), F(1)), (F(1, 4), F(1, 2)), (F(1, 100), F(1, 10))]


if __name__ == '__main__':
    shown = {m: [round(h, 4) for h in row] for m, row in OLIVER.items()}
    assert shown == {1: [.5, .099, .01, .001, .0001], 2: [.2353, .3448, .0399, .004, .0004], 10: [.01, .099, .5, .099, .01]}
    assert all(wall(x, m * x) == straight(m, x) for m in (1, 2, 10, -3, F(1, 2)) for x in STEPS)
    assert all(wall(x, 0) == 0 == wall(0, x) for x in STEPS)
    # a straight way is never higher than m^2 x, and it crosses the crest at x = 1/m^2
    assert all(abs(straight(m, s * x)) <= m ** 2 * x for m in range(-9, 10) for x in STEPS for s in (1, -1))
    assert all(wall(F(1, m ** 2), F(1, m)) == F(1, 2) for m in range(1, 9))
    # the crest, the ditch, and nothing is higher than the crest
    assert all(wall(x, y) == F(1, 2) and wall(-x, y) == -F(1, 2) and x == y ** 2 for x, y in GOAT)
    assert [round(hypot(x, y), 2) for x, y in GOAT] == [4.47, 1.41, .56, .1]
    assert all(abs(wall(F(a, 10), F(b, 10))) <= F(1, 2) for a in range(-30, 31) for b in range(-30, 31))
    # the ground before the house: never higher than the distance
    assert all(abs(front(F(a, 10), F(b, 10))) <= abs(F(b, 10)) for a in range(-30, 31) for b in range(-30, 31))
    assert all(abs(front(r * cos(t), r * sin(t)) - r * cos(t) ** 2 * sin(t)) < 1e-12 for r in (.1, 2, 5) for t in (k * pi / 20 for k in range(40)))
    assert front(3, 4) == 36 / 25 == 1.44 and front(F(3, 100), F(4, 100)) == F(144, 10000)
    # the questions
    assert all(abs(F(a) ** 3 / (F(a) ** 2 + F(b) ** 2)) <= abs(a) for a in range(-9, 10) for b in range(1, 10))
    spread = [(x ** 2 - y ** 2) / (x ** 2 + y ** 2) for x, y in ((1, 0), (.1, 0), (0, 1), (0, .1))]
    assert spread == [1, 1, -1, -1]
    print('ok')
