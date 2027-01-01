"""The numbers of N2 11.5: the room of the ball with radius 1 in n directions, its share of the crate, the corners and the skin."""
from fractions import Fraction as F
from itertools import product
from math import gamma, pi, sqrt


def ball(n):
    """Two directions more multiply the room by 2 pi / n. The chain begins with the length 2 and the area pi."""
    return {1: 2.0, 2: pi}[n] if n < 3 else 2 * pi / n * ball(n - 2)


def crate(n):
    """The share of the ball in the box with side 2 that fits round it."""
    return ball(n) / 2 ** n


def skin(n, part=.05):
    """The share of the ball in its outer 5 per cent."""
    return 1 - (1 - part) ** n


def rods(n):
    """The integral of (1 - r^2)^((n - 2)/2) r from 0 to 1, in middles."""
    k = 20000
    return sum((1 - ((i + .5) / k) ** 2) ** ((n - 2) / 2) * (i + .5) / k for i in range(k)) / k


if __name__ == '__main__':
    assert [round(ball(n), 2) for n in range(1, 11)] == [2, 3.14, 4.19, 4.93, 5.26, 5.17, 4.72, 4.06, 3.3, 2.55]
    # the same numbers by the closed formula with the gamma function, and the step by adding rods, discs and balls over a disc
    assert all(abs(ball(n) - pi ** (n / 2) / gamma(n / 2 + 1)) < 1e-9 for n in range(1, 40))
    assert all(abs(rods(n) - 1 / n) < 1e-5 for n in range(3, 9))
    assert abs(ball(4) - pi ** 2 / 2) < 1e-12 and abs(ball(5) - 8 * pi ** 2 / 15) < 1e-12 and abs(ball(6) - pi ** 3 / 6) < 1e-12
    # counted with small boxes in 4 directions, 24 on each side of the crate
    k = 24
    mids = [(2 * i + 1 - k) ** 2 for i in range(k)]
    inside = sum(a + b + c + d <= k * k for a, b, c, d in product(mids, repeat=4))
    assert abs(inside / k ** 4 * 16 - ball(4)) < .05
    # the largest one, and that the chain falls from there
    assert max(range(1, 200), key=ball) == 5 and all(ball(n) < ball(n - 2) for n in range(7, 200)) and 6 < 2 * pi < 7
    # with boxes of half the radius the ball with six directions counts more than the one with five
    assert [round(ball(n) * 2 ** n) for n in (5, 6)] == [168, 331]
    assert [round(100 * crate(n), 1) for n in (1, 2, 3, 4, 5, 10)] == [100, 78.5, 52.4, 30.8, 16.4, .2] and round(100 * crate(10), 2) == .25
    assert round(1 / crate(10)) == 402 and 2 ** 10 == 1024 and round(1e-6 / crate(20)) == 41 and round(ball(20), 3) == .026
    assert all(crate(n) < crate(n - 1) for n in range(2, 60))
    assert [round(sqrt(n), 2) for n in (2, 3, 4, 10, 100)] == [1.41, 1.73, 2, 3.16, 10]
    assert [round(100 * skin(n)) for n in (1, 2, 3, 10, 50)] == [5, 10, 14, 40, 92] and round(100 * skin(100), 1) == 99.4
    # think about it: ten lists; the sphere with side lengths doubled; the ball in 6 directions from that in 4
    assert sum(F(1, 9) for _ in range(10)) > 1 and sum(F(1, 16) for _ in range(10)) < 1 and F(5, 8) < 1
    assert round(ball(3) * 8, 1) == 33.5 and .5 ** 10 == 1 / 1024 and round(.9 ** 10, 2) == .35
    print('ok')
