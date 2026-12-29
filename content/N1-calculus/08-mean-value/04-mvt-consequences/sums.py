"""The numbers of N1 8.4: a night of ten hours, a pen, two strips of paper and forty metres.

Run: python3 sums.py
"""
from fractions import Fraction as F

EVENING, MIDNIGHT, MORNING = -4, 0, 6                                          # hours, midnight is nought
MOVED, YEARS = 40, 11                                                          # metres, years


def left(x):
    """The curve with two pieces: x divided by its size."""
    return 1 if x > 0 else -1


if __name__ == '__main__':
    hours = MORNING-EVENING
    assert hours == 10 and MOVED/hours == 4
    # four metres an hour are a little more than a millimetre a second
    assert round(4000/3600, 1) == 1.1
    assert left(-3) == left(-.01) == -1 and left(.01) == left(3) == 1
    # x^3 - 12x: the slope 3(x^2-4) is nought at -2 and 2
    f = lambda x: x**3-12*x                                                    # noqa: E731
    assert (f(-2), f(2), f(0)) == (16, -16, 0) and 3*(1-4) < 0 < 3*(9-4)
    # the slope 3x^2 and the place 2 at time 1 give x^3+1
    assert 1**3+1 == 2 and 5**3+1 == 126
    # Bernoulli: (1+x)^n is at least 1+nx
    assert all((1+F(k, 20))**n >= 1+n*F(k, 20) for k in range(-20, 61) for n in range(1, 12))
    assert round(1.01**10, 4) == 1.1046 and 1.01**10 > 1.1
    # fifteen an hour at the most: in ten minutes two and a half kilometres at the most
    assert 15/6 == 2.5
    # Racetrack Playa: two to five metres a minute are at most 0.3 kilometres an hour
    assert 5*60/1000 == .3
    print('ok')
