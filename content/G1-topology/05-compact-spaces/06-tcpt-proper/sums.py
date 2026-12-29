"""Every number of G1 5.6 that a reader can check: the addresses of the gates, and what comes back for each room."""
from fractions import Fraction as F
from math import atan, exp, pi

grid = [F(k, 40) for k in range(-4000, 4001)]       # the road from -100 to 100, in steps of 1/40
back = lambda f, a, b: [x for x in grid if a <= f(x) <= b]
ends = lambda xs: (min(xs), max(xs))

# the Small-Maker: one divided by one plus the square of the distance
small = lambda x: 1/(1+x*x)
assert [small(F(d)) for d in (0, 1, 2, 3)] == [1, F(1, 2), F(1, 5), F(1, 10)]
assert [1-small(F(d)) for d in (1, 2, 3)] == [F(1, 2), F(4, 5), F(9, 10)]       # the heights of the houses on the ball of 5.5
assert ends(back(small, F(1, 10), 1)) == (-3, 3)                                # the first room of Oliver
assert back(small, 0, F(1, 10)) == [x for x in grid if abs(x) >= 3]             # the second room: all the rest

# the table
square, cube = (lambda x: x*x), (lambda x: x**3-x)
assert ends(back(square, 0, 9)) == (-3, 3)
assert ends(back(cube, -6, 6)) == (-2, 2) and cube(2) == 6 and all(abs(cube(x)) > 6 for x in grid if abs(x) > 2)
assert ends(back(lambda x: exp(x), 0, 1)) == (-100, 0)                          # as far as the road goes
assert back(lambda x: atan(x), -2, 2) == grid and pi/2 < 2
assert back(small, 0, 1) == grid

# the third gate: the distance times itself, the angle doubled
z = lambda x, y: (x*x-y*y, 2*x*y)
for x, y in ((3, 0), (0, 3), (1, 2), (-2, 5)):
    u, v = z(x, y)
    assert u*u+v*v == (x*x+y*y)**2 and z(-x, -y) == (u, v)                      # two houses, one address: like socks
assert z(3, 0) == (9, 0) and z(0, 3) == (-9, 0)                                 # a quarter of a circle becomes half a circle

# puzzle 1: two rooms, the same two pieces of the road
two = back(square, 4, 9)
assert two == back(small, F(1, 10), F(1, 5)) == [x for x in grid if 2 <= abs(x) <= 3]
assert back(small, 0, F(1, 5)) == [x for x in grid if abs(x) >= 2]
