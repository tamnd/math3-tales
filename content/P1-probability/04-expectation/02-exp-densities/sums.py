"""The numbers of P1 4.2: the wedge of the ferry, the shapes, and the lamp in front of the long wall."""
from fractions import Fraction as F
from math import atan, exp, log, pi, sqrt, tan
from random import Random

CROSSINGS = [11, 9, 7, 5, 3, 1]              # 36 crossings, by the delay in pieces of ten minutes
MEAN = 20
HALF = 60 * (1 - 1 / sqrt(2))                # half of the wood lies on each side of this mark

def thick(x):
    """The thickness of the wedge at x minutes, for each minute."""
    return F(60 - x) / 1800

def wood(a, b):
    """The chance of a delay between a and b: the area of a slanted piece."""
    return (thick(a) + thick(b)) / 2 * (b - a)

def low(h):
    """The mean if each delay is rounded down to a multiple of h minutes."""
    n = int(60 / F(h))
    return sum(k * F(h) * wood(k * F(h), (k + 1) * F(h)) for k in range(n))

def pull(a, b):
    """The pull of the stretch from a to b of the wall, a and b >= 0: the integral of x / (pi (1 + x^2))."""
    return log((1 + b * b) / (1 + a * a)) / (2 * pi)

def beyond(b):
    """The chance that the spot is farther to the right than b."""
    return .5 - atan(b) / pi

def cut(left, right):
    """The balance point times the weight of the board when it is sawn off at -left and at right."""
    return pull(0, right) - pull(0, left)

def running(draw, n, seed):
    """The running means of n draws with a fixed start of the generator."""
    rng, s, out = Random(seed), 0., []
    for k in range(1, n + 1):
        s += draw(rng)
        out.append(s / k)
    return out

def delay(rng): return 60 * (1 - sqrt(1 - rng.random()))
def spot(rng): return tan(pi * (rng.random() - .5))

def integral(g, a, b, n=20_000):
    h = (b - a) / n
    return h * sum(g(a + (k + .5) * h) for k in range(n))

if __name__ == '__main__':
    assert sum(CROSSINGS) == 36 and [F(k, 36) for k in CROSSINGS] == [wood(10 * k, 10 * k + 10) for k in range(6)] and wood(0, 60) == 1
    assert round(float(thick(0)), 4) == .0333 and thick(30) == F(1, 60)
    # strips
    assert sum(10 * k * c for k, c in enumerate(CROSSINGS)) == 550 and low(10) == F(550, 36) and round(float(low(10)), 2) == 15.28
    assert [round(float(low(h)), 2) for h in (5, 1, F(1, 10))] == [17.57, 19.5, 19.95]
    assert all(low(h) < 20 < low(h) + F(h) for h in (10, 5, 1, F(1, 10)))
    assert all(low(h) == 20 - F(h) / 2 + F(h) ** 2 / 360 for h in (20, 10, 5, 2, 1, F(1, 10)))
    # the integral by its antiderivative and by thin strips
    assert F(30 * 60 ** 2 - F(60 ** 3, 3), 1800) == MEAN and abs(integral(lambda x: x * (60 - x) / 1800, 0, 60) - 20) < 1e-6
    # pulls to the two sides of 20, and of the middle 30
    assert abs(integral(lambda x: (20 - x) * (60 - x) / 1800, 0, 20) - integral(lambda x: (x - 20) * (60 - x) / 1800, 20, 60)) < 1e-6
    assert wood(0, 20) == F(5, 9) and wood(20, 60) == F(4, 9)
    assert round(HALF, 1) == 17.6 and abs(float(wood(F(0), F(HALF))) - .5) < 1e-9 and wood(0, 30) == F(3, 4)
    # the post: thickness e^(-x/10)/10
    assert abs(integral(lambda x: x * exp(-x / 10) / 10, 0, 400) - 10) < 1e-3 and round(10 * log(2), 1) == 6.9 and round(1 - exp(-1), 2) == .63
    # the lamp and the wall
    assert [round(pull(0, 10 ** k), 2) for k in (1, 2, 3, 4)] == [.73, 1.47, 2.2, 2.93]
    assert [round(1 / beyond(10 ** k)) for k in (1, 2, 3)] == [32, 314, 3142] and abs(beyond(1) - .25) < 1e-12
    assert abs(integral(lambda x: x / (pi * (1 + x * x)), 0, 100, 200_000) - pull(0, 100)) < 1e-4
    assert abs(cut(1000, 1000)) < 1e-12 and round(cut(1000, 2000), 2) == .22 and round(cut(1000, 10_000), 2) == .73
    assert round(cut(2000, 1000), 2) == -.22 and round(cut(100, 200), 2) == .22 and round(cut(100, 1000), 2) == .73
    # running means, 10,000 draws: an illustration
    a = running(delay, 10_000, 7)
    b = running(spot, 10_000, 7)
    assert abs(a[-1] - 20) < .5
    jump = max(abs(q - p) for p, q in zip(b[99:], b[100:], strict=False))
    print('last running means', round(a[-1], 2), round(b[-1], 2), 'largest jumps of the lamp', round(jump, 2))
    # think about it
    assert abs(integral(lambda x: x * x / 1800, 0, 60) - 40) < 1e-6
    assert abs(integral(lambda x: x * 2 / x ** 3, 1, 1000, 400_000) - 2 * (1 - 1 / 1000)) < 1e-3
    assert abs(integral(lambda x: 1 / x, 1, 1000, 400_000) - log(1000)) < 1e-3
    print('ok')
