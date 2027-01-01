"""The numbers of N2 14.1: the round tent over its cloth, two threads with their velocities, and lines that are turned round a mast."""
from fractions import Fraction as F
from math import cos, hypot, isclose, pi, sin

HOLE = (2, 2)
RADIUS = 3
BALL = 2
STEPS = (F(1, 10), F(1, 100))


def round_tent(u, v):
    """The place in space of the place (u, v) of the cloth."""
    return u, v, F(9, 2) - F(u * u + v * v) / 2 if not isinstance(u + v, float) else 4.5 - (u * u + v * v) / 2


def ball(phi, theta, a=BALL):
    return a * sin(phi) * cos(theta), a * sin(phi) * sin(theta), a * cos(phi)


def turned(g, h, theta):
    """A point at the distance g from the mast and the height h, turned round the mast."""
    return g * cos(theta), g * sin(theta), h


PROFILES = {
    'ball': lambda t: (2 * sin(t), 2 * cos(t)),
    'wall': lambda t: (2, t),
    'hat': lambda t: (t, 2 - t),
    'tyre': lambda t: (3 + cos(t), sin(t)),
}


def rope(u, v):
    return u + v, u + v, 0


if __name__ == '__main__':
    table = {(0, 0): F(9, 2), (1, 1): F(7, 2), (1, 2): 2, (2, 2): F(1, 2), (3, 0): 0}
    for (u, v), h in table.items():
        assert round_tent(u, v) == (u, v, h) and u * u + v * v <= RADIUS ** 2
    # the height is 0 exactly at the distance 3
    assert all(isclose(round_tent(3 * cos(t / 9), 3 * sin(t / 9))[2], 0, abs_tol=1e-12) for t in range(60))
    # the thread v = 2
    assert [round_tent(u, 2)[2] for u in (-2, -1, 0, 1, 2)] == [F(1, 2), 2, F(5, 2), 2, F(1, 2)]
    assert all(round_tent(u, 2)[2] == F(5, 2) - F(u * u) / 2 for u in range(-3, 4))
    # the velocities at the hole, by small steps and by the rule of slopes
    assert [round_tent(2 + h, 2)[2] for h in STEPS] == [F(59, 200), F(47995, 100000)]
    assert [(round_tent(2 + h, 2)[2] - F(1, 2)) / h for h in STEPS] == [F(-205, 100), F(-2005, 1000)]
    assert [(round_tent(2, 2 + h)[2] - F(1, 2)) / h for h in STEPS] == [F(-205, 100), F(-2005, 1000)]
    for h in (1e-4, 1e-6):
        assert abs((round_tent(2. + h, 2.)[2] - .5) / h + 2) < h
    # a mixed way with the speeds 1 and -1 stays at the same height at the first moment
    assert abs((round_tent(2 + 1e-6, 2 - 1e-6)[2] - .5) / 1e-6) < 1e-5
    # the ball: each place has the distance 2, the tilt 0 gives one place, and the turn 0 and the full turn give the same line
    assert all(isclose(hypot(*ball(i / 5, j / 3)), 2) for i in range(16) for j in range(19))
    assert all(ball(0, j)[2] == 2 and hypot(*ball(0, j)[:2]) == 0 for j in range(7))
    assert all(all(isclose(a, b, abs_tol=1e-12) for a, b in zip(ball(i / 5, 0), ball(i / 5, 2 * pi), strict=True)) for i in range(16))
    assert all(isclose(a, b, abs_tol=1e-12) for a, b in zip(ball(pi / 2, 0), (2, 0, 0), strict=True))
    assert all(isclose(a, b, abs_tol=1e-9) for a, b in zip(ball(pi / 6, pi / 2), (0, 1, 3 ** .5), strict=True))
    # the same ball from the half circle beside the mast
    assert all(isclose(a, b, abs_tol=1e-12) for a, b in zip(turned(*PROFILES['ball'](1.1), .7), ball(1.1, .7), strict=True))
    # the tyre: distance from the mast between 2 and 4, and each place has the distance 1 from the ring in the middle
    for i in range(20):
        x, y, z = turned(*PROFILES['tyre'](i / 3), i / 5)
        assert 2 <= hypot(x, y) <= 4 and isclose((hypot(x, y) - 3) ** 2 + z * z, 1)
    # the rope: all on one line
    assert rope(1, 2) == rope(2, 1) == (3, 3, 0)
    # the questions
    assert round_tent(0, 3) == (0, 3, 0) and round_tent(-1, 2) == (-1, 2, 2)
    print('ok')
