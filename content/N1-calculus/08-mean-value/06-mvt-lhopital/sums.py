"""The numbers of N1 8.6: the ways of the pony, the mare and the goose, in metres, t minutes after the start.

Run: python3 sums.py
"""
from fractions import Fraction as F
from math import cos, sin, sqrt

PONY, MARE = (0, 0, 60, -10), (0, 0, 30, 10)                                   # coefficients of 1, t, t^2, t^3
GOOSE, CAT, WATCHMAN = (0, 40), (0, 45, -15), (0, 15, 15)
AHEAD = (10, 20)                                                               # metres from the gate: the pony's nose, the mare's tail
STAMPS = (F(1), F(1, 2), F(1, 10), F(1, 100))


def at(p, t):
    return sum(c*t**k for k, c in enumerate(p))


def down(p):
    """One floor down: the coefficients of the derivative."""
    return tuple(k*c for k, c in enumerate(p))[1:] or (0,)


def ahead(p, d):
    return (p[0]+d, *p[1:])


if __name__ == '__main__':
    assert [at(PONY, t) for t in STAMPS[:2]] == [50, F(55, 4)] and [at(MARE, t) for t in STAMPS[:2]] == [40, F(35, 4)]
    assert (round(at(PONY, .1)*100), round(at(MARE, .1)*100)) == (59, 31) and (round(at(PONY, .01)*1000), round(at(MARE, .01)*1000)) == (6, 3)
    q = [at(PONY, t)/at(MARE, t) for t in STAMPS]
    assert [round(float(x), 2) for x in q] == [1.25, 1.57, 1.9, 1.99] and all(x < 2 for x in q)
    # the speeds are nought against nought again, one floor below it is a hundred and twenty against sixty
    v, w = down(PONY), down(MARE)
    assert v == (0, 120, -30) and w == (0, 60, 30) and (at(v, 0), at(w, 0)) == (0, 0)
    assert (at(down(v), 0), at(down(w), 0)) == (120, 60)
    assert (at(v, 1), at(w, 1)) == (90, 90)
    # Oliver's grey sledge does what the mare does, 1.9 times: is there an instant before the tenth of a minute at which the pony is as fast?
    k = q[2]; c = (120-60*k)/(30+30*k)
    assert 0 < c < STAMPS[2] and abs(at(v, c)-k*at(w, c)) == 0 and round(float(c*60), 1) == 4.0
    # with the head start: half as far at the start, and the nose touches the tail after one minute, at the same speed
    p, m = ahead(PONY, AHEAD[0]), ahead(MARE, AHEAD[1])
    assert F(at(p, 0), at(m, 0)) == F(1, 2) and at(p, 1) == at(m, 1) == 60
    assert all(at(p, F(i, 100)) < at(m, F(i, 100)) for i in range(100)) and at(p, F(1, 100))/at(m, F(1, 100)) < F(51, 100)
    # the goose is off at once: against the mare there is no bound
    assert at(GOOSE, F(1, 100))/at(MARE, F(1, 100)) > 130
    assert at(CAT, 1) == at(WATCHMAN, 1) == 30 and at(down(CAT), 0)/at(down(WATCHMAN), 0) == 3
    # the first letter of the secret: the root
    assert abs((sqrt(1+1e-6)-1)/1e-6-.5) < 1e-6
    # puzzles
    assert F(4*2**3, 3*2**2) == F(8, 3) and abs((2.0001**4-16)/(2.0001**3-8)-8/3) < 1e-3
    assert abs(((1.0001**5)-1)/((1.0001**3)-1)-5/3) < 1e-3
    x = 1e-3; assert abs((sqrt(1+x)-1-x/2)/x**2+1/8) < 1e-3
    x = 1e-4; assert abs(x*sin(1/x)) <= x and abs(cos(1/x)) <= 1
    print('ok')
