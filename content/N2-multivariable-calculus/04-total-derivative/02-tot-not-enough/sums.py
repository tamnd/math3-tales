"""Checks each number of N2 4.2. The first model of Edmund has the height 20xy/(x*x+y*y) and the second x*x*y/(x*x+y*y), all in centimetres."""
from fractions import Fraction as F
from math import cos, isclose, pi, sin, sqrt


def m(x, y): return 0 if x == y == 0 else 20*x*y/(x*x + y*y)
def k(x, y): return 0 if x == y == 0 else x*x*y/(x*x + y*y)


def at(d, r, f): return f(r*cos(d*pi/180), r*sin(d*pi/180))


# the first model: level on both strings, ten up in the northeast and southwest, ten down in the other two corners
for r in (.1, 1, 10, 50):
    assert m(r, 0) == m(0, r) == m(-r, 0) == m(0, -r) == 0
    assert isclose(at(45, r, m), 10) and isclose(at(225, r, m), 10) and isclose(at(135, r, m), -10) and isclose(at(315, r, m), -10)
    assert isclose(at(15, r, m), 5) and isclose(at(30, r, m), 8.66, abs_tol=.01)
# the table of the northeast way: distance in centimetres, height, height for each centimetre
for r, s in ((40, '0.25'), (10, '1'), (1, '10'), (F(1, 10), '100')): assert F(10)/r == F(s)
# the law of Oliver on the shoulder
assert F('-0.4')+F('0.3') == F('-0.1') and round(-.1/sqrt(2), 2) == -.07
# the second model
for r in (.1, 1, 10, 50):
    assert k(r, 0) == k(0, r) == 0 and round(at(45, r, k)/r, 2) == .35 and round(at(135, r, k)/r, 2) == .35 and round(at(315, r, k)/r, 2) == -.35
    assert max(abs(at(d, r, k)) for d in range(360)) <= r/2
assert round(at(45, 10, k), 1) == 3.5
# puzzle 1: xy/(x*x+y*y) on the line y = 2x is 2/5, also at 0.001
assert F(1*2, 1+4) == F(2, 5)
# puzzle 2: the root of |xy| is nought on both strings, and on the diagonal it is |t|, with a step of one 1/sqrt(2)
assert isclose(sqrt(abs(3*3)), 3) and round(1/sqrt(2), 2) == .71
# puzzle 3: the slope of the snow of 2.4, x*x*y/(x**4+y*y), in the direction (1,1) is 1, and on y = x*x it is one half
t = F(1, 10**4)
assert isclose(float((t*t*t/(t**4+t*t))/t), 1, abs_tol=1e-6) and t*t*t*t/(t**4+t**4) == F(1, 2)
# the play: heights that the cat can have one millimetre from the middle
hs = {d: round(at(d, .1, m), 2) for d in range(0, 360, 5)}
assert [d for d in hs if abs(hs[d]) < .01] == [0, 90, 180, 270]
assert [d for d in hs if abs(hs[d]-10) < .01] == [45, 225] and [d for d in hs if abs(hs[d]+5) < .01] == [105, 165, 285, 345]
print('N2 4.2: all numbers are right')
