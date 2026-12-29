"""Checks each number of N2 4.3. The snow is the shoulder of 4.1, in metres from the red stake. A door is a pair of tilts, to the east and to the north."""
from fractions import Fraction as F
from math import atan2, cos, pi, sin, sqrt


def snow(a, b): return F(-4, 10)*a + F(3, 10)*b - (a*a + 2*b*b)/4000
def gap(a, b, p, q): return p*a + q*b - snow(a, b)          # plus: air under the door


RIGHT, LEVEL = (F(-4, 10), F(3, 10)), (F(0), F(0))
# the table, to the east
for d, g0, r0, g1, r1 in ((100, '42.5', '.425', '2.5', '.025'), (10, '4.025', '.4025', '.025', '.0025'), (1, '.40025', '.40025', '.00025', '.00025')):
    d = F(d)
    assert gap(d, 0, *LEVEL) == F(g0) and F(g0)/d == F(r0) and gap(d, 0, *RIGHT) == F(g1) and F(g1)/d == F(r1)
# the glass
for d, r0, r1 in ((200, '.45', '.05'), (20, '.405', '.005'), (2, '.4005', '.0005')): assert gap(F(d), 0, *LEVEL)/d == F(r0) and gap(F(d), 0, *RIGHT)/d == F(r1)
# the first try: 40 cm, 4 cm, 4 mm, and snow on top of it to the west
assert [round(float(gap(F(d), 0, *LEVEL))*1000) for d in (F(1), F(1, 10), F(1, 100))] == [400, 40, 4] and gap(F(-1), 0, *LEVEL) < 0
# at most |h|/2000 for each metre, in all directions
for d in (100, 10, 1):
    for k in range(0, 360, 5):
        a, b = F(d*cos(k*pi/180)), F(d*sin(k*pi/180))
        assert 0 <= float(gap(a, b, *RIGHT)/d) <= d/2000 + 1e-12
assert gap(0, F(100), *RIGHT)/100 == F(100, 2000)
# slopes read on the door
s = 1/sqrt(2)
assert round(-.4*-s + .3*s, 2) == .49 and round(-.4*-s + .3*-s, 2) == .07 and RIGHT[0] + RIGHT[1] == F(-1, 10)
# southeast by east: the way of the steepest descent is 37 degrees south of the east, and the compass point is 33.75
assert abs(atan2(.3, .4)*180/pi - 33.75) < 11.25/2
# the football, radius 11 cm
f = lambda d: 11 - sqrt(121 - d*d)
assert round(f(4), 1) == .8 and .7 < f(4) < .8 and f(2) < .2 and abs(f(4)/f(2) - 4) < .2
# puzzles
for h in (F(1, 10), F(1, 100)): assert (2 + h)*(3 + h) - (6 + 5*h) == h*h
for d in (F(1), F(1, 10)): assert abs(gap(0, d, F(-4, 10), F(2, 10)) + d/10) <= F(1, 2000)


# the play: the worst gap for each metre among 24 directions, on the snow and on the second plaster of 4.2
def worst(p, q, d, f): return max(abs(p*d*cos(k*pi/12) + q*d*sin(k*pi/12) - f(d*cos(k*pi/12), d*sin(k*pi/12))) for k in range(24))/d
def shoulder(a, b): return -.4*a + .3*b - (a*a + 2*b*b)/4000
def plaster(a, b): return a*a*b/(a*a + b*b)


T = [i/20 for i in range(-12, 13)]
assert worst(0, 0, .01, shoulder)*.01 < .01                                            # job 1: the gap alone is easy
assert [(p, q) for p in T for q in T if worst(p, q, 1, shoulder) <= .01] == [(-.4, .3)]  # job 2: only one door
assert worst(-.4, .3, 100, shoulder) > .01 >= worst(-.4, .3, 10, shoulder)
assert min(worst(p, q, 1, plaster) for p in T for q in T) > .15                         # job 3: no door
print('N2 4.3: all numbers are right', round(min(worst(p, q, 1, plaster) for p in T for q in T), 3))
