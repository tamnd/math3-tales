"""Checks each number of N2 2.4: the old snow at the post, the straight ways, the bent way, the puzzles and the play."""
from fractions import Fraction as F
from math import cos, pi, sin


def snow(x, y):
    """The height in metres. x and y count tens of metres from the post, and south of the rope the ground is bare."""
    return F(0) if y <= 0 else F(x)*x*y/(F(x)**4+F(y)*y)


# the table: metres to the east of the post, and the height in centimetres on the flat, the middle and the steep way
rows = []
for metres in (F(10), F(5), F(5, 2), F(1), F(1, 10)):
    x = metres/10
    rows.append([round(float(100*snow(x, m*x)), 1) for m in (F(1, 2), F(1), F(2))])
assert rows == [[40.0, 50.0, 40.0], [50.0, 40.0, 23.5], [40.0, 23.5, 12.3], [19.2, 9.9, 5.0], [2.0, 1.0, 0.5]]
for m in (F(1, 2), F(1), F(2)):  # on each straight way there is one hump of half a metre, and it stands at x = m
    assert snow(m, m*m) == F(1, 2) and all(snow(F(k, 40), m*F(k, 40)) <= F(1, 2) for k in range(1, 200))
assert [(10*m, 10*m*m) for m in (F(1), F(1, 2), F(1, 4))] == [(10, 10), (5, F(5, 2)), (F(5, 2), F(5, 8))]
assert all(snow(F(1, n), F(1, n*n)) == F(1, 2) for n in range(1, 60))  # the bent way
assert 160-120 == 40 and 120+50 == 170  # salt, goat, and the goat on the ridge
assert (F(1, 10)**2*10, F(1, 100)**2*10) == (F(1, 10), F(1, 1000))  # one metre east: 10 cm north; 10 cm east: 1 mm north
# where the ridge is at least 40 centimetres high it lies between y = x*x/2 and y = 2*x*x
assert snow(F(1, 10), F(1, 200)) == snow(F(1, 10), F(2, 100)) == F(2, 5)

# the puzzles
assert all(abs(F(x*x*y, x*x+y*y)) <= abs(y) for x in range(1, 30) for y in range(-20, 21))
assert F(1*1, 1+1) == F(1, 2) and F(2, 5) == F(2*1, 1+4)
assert snow(-1, 1) == F(1, 2)


# the play: three drifts, the value at the end of a straight way y = mx and of a bent way y = c*x*x
def end(f, way): return f(1e-7, way(1e-7))  # noqa: E302


DRIFTS = [lambda x, y: x*x*y/(x**4+y*y), lambda x, y: x*x*y/(x*x+y*y), lambda x, y: x*y/(x*x+y*y)]
for m in (.25, .5, 1, 2, 4):
    st, be = [round(end(f, lambda x, m=m: m*x), 3) for f in DRIFTS], [round(end(f, lambda x, m=m: m*x*x), 3) for f in DRIFTS]
    good = .5 <= m <= 2
    assert st[:2] == [0, 0] and (st[2] >= .4) == good and be[1:] == [0, 0] and (be[0] >= .4) == good
assert all(abs(DRIFTS[1](r*cos(k*pi/20), r*sin(k*pi/20))) <= r for r in (1, .1, .01) for k in range(40))
print('N2 2.4: all numbers are right')
