"""The numbers of A1 7.3: a barn with three leaning edges, three pulls, and a mistake with a factor of two."""
from fractions import Fraction as F
from math import cos, factorial, radians


def det(m):
    """The determinant of a table with three rows, by the six products."""
    (a, b, c), (d, e, f), (g, h, i) = m
    return a*e*i+b*f*g+c*d*h-c*e*g-b*d*i-a*f*h


def take(m, row, times, other):
    """Take so many times the other row away from a row."""
    m = [list(r) for r in m]
    m[row] = [x-times*y for x, y in zip(m[row], m[other], strict=True)]
    return m


barn = [[2, 1, 1], [2, 3, 1], [2, 2, 4]]
one = take(barn, 1, 1, 0)
two = take(one, 2, 1, 0)
three = take(two, 2, F(1, 2), 1)
assert one == [[2, 1, 1], [0, 2, 0], [2, 2, 4]]
assert two == [[2, 1, 1], [0, 2, 0], [0, 1, 3]]
assert three == [[2, 1, 1], [0, 2, 0], [0, 0, 3]]
assert det(barn) == det(one) == det(two) == det(three) == 2*2*3 == 12

# ---- the first edge, for people who like tidy barns
tidy = take(take(three, 0, F(1, 3), 2), 0, F(1, 2), 1)
assert tidy == [[2, 0, 0], [0, 2, 0], [0, 0, 3]] and det(tidy) == 12

# ---- Alice doubles the last row to get rid of the half
double = [two[0], two[1], [2*x for x in two[2]]]
assert double[2] == [0, 2, 6]
wrong = take(double, 2, 1, 1)
assert wrong[2] == [0, 0, 6] and 2*2*6 == 24 == 2*det(barn)

# ---- the three jobs of the play
second = [[0, 2, 1], [1, 1, 0], [2, 0, 3]]
assert det(second) == -8
s = [second[1], second[0], second[2]]
s = take(take(s, 2, 2, 0), 2, -1, 1)
assert s == [[1, 1, 0], [0, 2, 1], [0, 0, 4]] and det(s) == 8
flat = [[1, 2, 1], [2, 1, 0], [3, 3, 1]]
f = take(take(take(flat, 1, 2, 0), 2, 3, 0), 2, 1, 1)
assert f[2] == [0, 0, 0] and det(flat) == 0

# ---- the puzzles
p = take(take([[1, 1, 0], [1, 3, 2], [2, 2, 5]], 1, 1, 0), 2, 2, 0)
assert p == [[1, 1, 0], [0, 2, 2], [0, 0, 5]] and det(p) == 10
assert det([[0, 3, 1], [2, 1, 1], [0, 0, 4]]) == -24 and det([[2, 1, 1], [0, 3, 1], [0, 0, 4]]) == 24
q = take(take([[1, 0, 2], [0, 1, 1], [2, 3, 7]], 2, 2, 0), 2, 3, 1)
assert q[2] == [0, 0, 0]

# ---- the experiment: a frame of 6 by 10 that is pushed over by 30 and by 60 degrees keeps its edges and loses room
assert round(60*cos(radians(30))) == 52 and round(60*cos(radians(60))) == 30

# ---- the work for a table with n rows: multiplications and divisions of the elimination
def work(n):
    return sum((k-1)+(k-1)**2 for k in range(1, n+1))+n-1


assert work(20) == 2679 and round(20**3/3) == 2667

# ---- all the products for a table of twenty: a billion a second, for 77 years
assert round(factorial(20)/1e9/(365.25*24*3600)) == 77
