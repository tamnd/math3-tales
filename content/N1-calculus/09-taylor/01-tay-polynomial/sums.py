"""Every number of N1 9.1: Oliver's cube, the three copies of the way, and the puzzles."""
from fractions import Fraction as F
from math import factorial, isclose, pi, sin


def copy(corner, u):                            # the corner is the list of the numbers floor by floor
    return sum(F(d, factorial(k))*u**k for k, d in enumerate(corner))


def way(n, x):                                  # the copy of the sine up to the power n
    return copy([(0, 1, 0, -1)[k % 4] for k in range(n+1)], F(x))


# Oliver's slip: x^3 at the place 1
cube = [1, 3, 6, 6]
assert 1+3+6+6 == 16 and 2**3 == 8 and 16-8 == 8
assert [F(d, factorial(k)) for k, d in enumerate(cube)] == [1, 3, 3, 1]
assert all(copy(cube, F(x)-1) == F(x)**3 for x in (-5, 0, 1, 2, 3, F(7, 2)))
assert 1+6+12+8 == 27 and 1-3+3-1 == 0

# the way: a rope is 40 metres
assert factorial(3) == 6 and factorial(5) == 120
top3 = 2**.5                                    # the second copy x - x^3/6 is highest where 1 - x^2/2 = 0
assert 56 < 40*top3 < 57
lo, hi = 1.5, 1.7                               # the third copy is highest where 1 - x^2/2 + x^4/24 = 0
for _ in range(60):
    m = (lo+hi)/2
    lo, hi = (m, hi) if 1-m*m/2+m**4/24 > 0 else (lo, m)
assert isclose(lo, (6-12**.5)**.5) and 63 < 40*lo < 64 and abs(40*lo-40*pi/2) < 1 and abs(63-40*pi/2) < 1
assert 160 == 4*40 and way(1, 4) == 4 and -7 < way(3, 4) < -6 and 1.8 < way(5, 4) < 2.0
assert way(5, F(41, 10)) > way(5, 4)            # and it gets steeper
assert abs(float(way(5, 1))-sin(1)) < 3e-4      # near the gate the copies are one line

# the copies for the wall
g = [factorial(k) for k in range(5)]            # 1/(1-x) has the derivative k! on floor k
assert [F(d, factorial(k)) for k, d in enumerate(g)] == [1]*5
root = [F(1), F(1, 2), F(-1, 8), F(1, 16)]      # its square is 1 + x up to the third power
assert [sum(root[i]*root[k-i] for i in range(k+1)) for k in range(4)] == [1, 1, 0, 0]

# puzzles
assert copy([2, -1, 4], 3) == 17 and [F(d, factorial(k)) for k, d in enumerate([2, -1, 4])] == [2, -1, 2]
assert 5**2 == 25 and 25+10+1 == 36 == 6**2
assert g == [1, 1, 2, 6, 24]

# cards
assert 1712-1671 == 41 and 1712-41 == 1671
print('sums ok')
