"""The numbers of N2 3.4. The Elbow is y = x^2, and one square is ten metres."""
from fractions import Fraction as F
from math import hypot, isclose, pi, sqrt

# the box: it bears the push v^2/r = 2 metres in a second in a second
V = 4
assert F(V*V, 8) == 2 and F(V*V, 7) > 2 and F(V*V, 10) < 2 and F(V*V, 5) == F(16, 5)

# the way: half an hour of pulling is not enough for 2,200 metres, three quarters are
assert 6600-4400 == 2200 and 2200/45*60 < 3000

# the thread: ten metres to both arms and to the tip, but not between them
def far(x): return 10*hypot(x, x*x-1)


assert far(1) == far(-1) == far(0) == 10 and 10*(1-(-1)) == 20
assert isclose(far(.5), 9.01, abs_tol=.01)

# the circle through (-h, h^2), (0, 0), (h, h^2) in metres
def ring(h): return 10*(1+h*h)/2


for h in (F(1), F(1, 2), F(1, 4), F(1, 10)):
    r = ring(h)/10
    assert h*h+(h*h-r)**2 == r*r
assert [round(float(ring(h)), 2) for h in (F(1), F(1, 2), F(1, 4), F(1, 10))] == [10, 6.25, 5.31, 5.05]
assert ring(0) == 5

# the radius of the bend itself, in metres
def rho(x): return 10*(1+4*x*x)**1.5/2


assert rho(0) == 5 and round(rho(1)) == 56

# the best circle at (x, x^2) changes sides there, except at the tip: the third order of the gap is not zero
def gap(x, h):
    r, w = rho(x)/10, sqrt(1+4*x*x)
    cx, cy = x-2*x/w*r, x*x+r/w
    return hypot(x+h-cx, (x+h)**2-cy)-r


assert gap(.5, .05)*gap(.5, -.05) < 0 and gap(0, .1) > 0 and gap(0, -.1) > 0

# the puzzles
assert F(2*2, 2) == 2 and 1/F(2, 8) == 4

# the play: the places and the answers
assert round(rho(.5), 1) == 14.1
assert round(rho(.3), 1) == 7.9 and round(rho(.35), 1) == 9.1      # half a metre is one step of the play
assert isclose(2*pi*8/V, 12.57, abs_tol=.01)
assert isclose(180/pi/5, 11.46, abs_tol=.01) and isclose(180/pi/8, 7.16, abs_tol=.01)
print('N2 3.4: all numbers are right')
