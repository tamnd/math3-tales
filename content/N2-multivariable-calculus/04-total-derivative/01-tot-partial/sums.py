"""Checks each number of N2 4.1. In metres, the snow is -0.4 a + 0.3 b - (a*a + 2*b*b)/4000 above the foot of the red stake."""
from fractions import Fraction as F
from math import cos, isclose, pi, sin, sqrt


def h(x, y): return F(39, 2) - F(x*x + 2*y*y)/40            # lengths of 100 metres from the top of the Knob
def g(a, b): return F(-4, 10)*a + F(3, 10)*b - (a*a + 2*b*b)/4000
def u(a, b): return -.4*a + .3*b - (a*a + 2*b*b)/4000


# the two formulas are one shoulder
for a, b in ((100, 0), (0, 100), (-300, 200), (7, -9)):
    assert g(F(a), F(b)) == 100*(h(8 + F(a, 100), -3 + F(b, 100)) - h(F(8), F(-3)))
assert h(F(8), F(-3)) == F('17.45') and h(F(0), F(0)) == F('19.5')
# the table with the steps
for n, east, pe, north, pn in ((100, '-42.5', '-0.425', '25', '0.25'),
                               (10, '-4.025', '-0.4025', '2.95', '0.295'), (1, '-0.40025', '-0.40025', '0.2995', '0.2995')):
    assert g(F(n), F(0)) == F(east) and F(east)/n == F(pe)
    assert g(F(0), F(n)) == F(north) and F(north)/n == F(pn)
# the partial derivatives at (8, -3)
assert F(-8, 20) == F('-0.4') and F(3, 10) == F('0.3')
# the corner peg: ten centimetres lower, 1.41 metres away, seven centimetres for one metre
assert round(u(1, 1), 2) == -.10 and round(sqrt(2), 2) == 1.41 and round(u(1, 1)/sqrt(2), 2) == -.07


def slope(deg, n=1): return u(n*cos(deg*pi/180), n*sin(deg*pi/180))/n


# the clock on paper, and the opposite numbers
assert [round(slope(d), 2) for d in range(0, 360, 45)] == [-.40, -.07, .30, .49, .40, .07, -.30, -.50] and round(slope(135), 2) == .49
for d in range(0, 180, 5): assert abs(slope(d) + slope(d + 180)) < .001
assert slope(45) < 0 < slope(90)
# puzzles
assert 1*2**2 == 4 and 2*1*2 == 4
s = F(1, 10**6)
assert isclose(float(((1 + 3*s)*(2 + 4*s)**2 - 4)/s), 28, abs_tol=1e-3) and F(28, 5) == F('5.6')
assert F('0.2')*2 == F('0.4')


# the play: each job has an answer with a step of one metre, and with 100 metres the number is another one
def good(job, d, n=1):
    v = round(slope(d, n), 3)
    return (abs(v - .3) <= .012, abs(v + .4) <= .012, -.10 <= v <= -.04)[job]


for job, answers in enumerate(((90, 195), (0, 285), (45, 240))):
    assert [d for d in range(0, 360, 5) if good(job, d)] == list(answers), [d for d in range(0, 360, 5) if good(job, d)]
print('N2 4.1: all numbers are right')
