"""The numbers of N1 16.5: the two tanks, their pipes, minute 10, the cake of soap and the rule for adding minutes."""
from fractions import Fraction
from math import cos, factorial, sin

TIMES = tuple(range(7))                                            # the minutes of the table
PLACES = tuple((cos(t), sin(t)) for t in TIMES)
STARTS = ((1, 0), (0, 1))


def pipe(n, x):
    """What pipe n brings to its tank: even numbers go to tank 3, odd ones to tank 4. The signs come in pairs."""
    return Fraction((-1)**(n // 2) * x**n, factorial(n))


def tank(which, x, last):
    """The sum of the pipes up to the number last. which is 0 for tank 3 and 1 for tank 4."""
    return sum(pipe(n, x) for n in range(which, last + 1, 2))


TEN = tuple(float(pipe(n, 10)) for n in range(1, 34, 2))           # tank 4 at minute 10

if __name__ == '__main__':
    for x in (1, 2, 3, 6, 10):
        assert abs(float(tank(0, x, 60)) - cos(x)) < 1e-9 and abs(float(tank(1, x, 61)) - sin(x)) < 1e-9
    # minute 1: the first pipes
    print([round(float(pipe(n, 1)), 5) for n in range(8)], [round(float(tank(n % 2, 1, n)), 5) for n in range(8)])
    assert [round(float(tank(0, 1, n)), 4) for n in (2, 4, 6)] == [.5, .5417, .5403]
    assert [round(float(tank(1, 1, n)), 4) for n in (3, 5, 7)] == [.8333, .8417, .8415]
    # minute 10
    total = 0
    for n, v in zip(range(1, 34, 2), TEN, strict=True):
        total += v
        print(n, round(v, 2), round(total, 2))
    assert max(abs(v) for v in TEN) == TEN[4] and round(TEN[4], 2) == 2755.73 and round(sin(10), 3) == -.544
    assert abs(float(tank(1, 10, 27)) - sin(10)) > .01 and abs(float(tank(1, 10, 29)) - sin(10)) < .01
    # the soap
    print([(round(a, 4), round(b, 4), round(a * a, 4), round(b * b, 4)) for a, b in PLACES])
    assert all(abs(a * a + b * b - 1) < 1e-12 for a, b in PLACES)
    # two runs together
    (a, b), (c, d) = PLACES[1], PLACES[2]
    assert round(2 * a * b, 4) == round(d, 4) == .9093 and round(a * a - b * b, 4) == round(c, 4) == -.4161
    assert round(.8415 * .5403 * 2, 4) == .9093 and round(.5403**2 - .8415**2, 4) in (-.4162, -.4161)
    assert round(2 * c * d, 4) == round(sin(4), 4) == -.7568 and round(c * c - d * d, 4) == round(cos(4), 4) == -.6536
    print(sin(1) + sin(1), round(sin(.5), 4), .5 - .125 / 6)
    assert .5 - .125 / 6 < sin(.5) < .5
