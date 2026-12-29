"""Every number of G1 5.5 that a reader can check: the hooks of the cupboard, the ball of glass, the rug at the lamp."""
from fractions import Fraction as F
from itertools import combinations
from math import ceil, hypot, sqrt

# the cupboard: the first 30 hooks are one step from the corner and all equally far apart
hook = lambda i: [int(i == j) for j in range(30)]
far2 = {sum((a-b)**2 for a, b in zip(hook(i), hook(j), strict=True)) for i, j in combinations(range(30), 2)}
assert far2 == {2} and 1.41 < sqrt(2) < 1.42
assert 2*.5 < sqrt(2)                           # a round rug of radius 1/2 does not reach two hooks

# the ball is one step tall and stands on the ground at 0; the lamp is at the top, at (0, 1)
def glass(t): return t/(1+t*t), t*t/(1+t*t)

for t in map(F, (1, 2, 3, 4, F(1, 2), 7, 1000)):
    x, z = glass(t)
    assert x*x+(z-F(1, 2))**2 == F(1, 4)        # on the ball
    assert x == t*(1-z)                         # on the straight line from the lamp to the point t of the ground
    assert x*x+(1-z)**2 == 1/(1+t*t)            # the square of the distance to the lamp
assert [glass(F(t))[1] for t in (1, 2, 3, 4)] == [F(1, 2), F(4, 5), F(9, 10), F(16, 17)]
assert abs(1/sqrt(1+1000**2)-1/1000) < 1e-9     # a thousand steps away, a thousandth of a step from the lamp
assert [6*glass(F(t))[1] for t in (1, 2, 3)] == [3, F(24, 5), F(27, 5)]   # the drawing: 3 cm, 4.8 cm, 5.4 cm

# five thousand steps away a house of 10 metres is smaller on the glass than the wave of green light, 550 millionths of a millimetre
assert 10/(1+5000**2) < 550e-9 < 10/(1+3000**2)

# the rug at the lamp: everything farther than R; the rest is covered by open rugs of radius 1 on a square net
# the step of the net is 1.4 and not sqrt(2), because then the corners of the squares would be bare
def rugs(R):
    s, m = 1.4, ceil(R)+1
    near = lambda k: max(0.0, abs(k*s)-s/2)
    return sum(hypot(near(i), near(j)) <= R for i in range(-m, m+1) for j in range(-m, m+1))

assert hypot(.7, .7) < 1
assert [rugs(R) for R in (1, 2, 10)] == sorted(rugs(R) for R in (1, 2, 10)) and rugs(10) >= 100

# puzzle 2: the hops 1, -2, 3, -4, ... leave each fence for ever
for fence in (5, 40): assert all(abs((-1)**(n+1)*n) > fence for n in range(fence+1, 400))
