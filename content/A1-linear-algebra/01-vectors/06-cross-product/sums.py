"""Check the numbers of A1 1.6. Run: python3 sums.py"""
from math import hypot, isclose, sqrt


def cross(a, b):
    return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


X, Y, Z = (1, 0, 0), (0, 1, 0), (0, 0, 1)
assert cross(X, Y) == Z and cross(Y, X) == (0, 0, -1)          # from X to Y is against the clock from above, and the thumb goes up

# the broom, in centimetres from the middle of the leg. Pushes in newtons; the last turn needs 100 newton metres = 10,000 here
near, end = (30, 0, 0), (120, 0, 0)
square, askew, along = (0, -100, 0), (60, -80, 0), (-100, 0, 0)
assert hypot(*askew) == 100
assert [cross(r, f)[2] for r, f in ((near, square), (end, askew), (end, along), (end, square))] == [-3000, -9600, 0, -12000]
assert cross(square, end) == (0, 0, 12000)

# the two lines of sight of 1.5
a, o = (1, 10, -2), (1, 20, 1)
n = cross(a, o)
assert n == (10*1+2*20, -2*1-1*1, 1*20-10*1) == (50, -3, 10)
assert (50*1-3*10-10*2, 50*1-3*20+10*1) == (0, 0) == (dot(n, a), dot(n, o))
assert isclose(dot((10, 0, 0), n)/sqrt(dot(n, n)), 9.8, abs_tol=.02)

# the length is an area: base times height, for the arrows of the handbook
assert cross((2, 0, 0), (1, 1.5, 0)) == (0, 0, 3)
for u, v in ((a, o), (end, askew), ((-3, 2, 0), (-3, 0, 1))):
    assert dot(cross(u, v), cross(u, v)) == dot(u, u)*dot(v, v)-dot(u, v)**2
    assert cross(v, u) == tuple(-x for x in cross(u, v))

# puzzles
assert cross((-3, 2, 0), (-3, 0, 1)) == (2, 3, 6)
assert (2*-3+3*2, 2*-3+6*1) == (0, 0)
assert cross((1, 2, 0), (3, 1, 0)) == (0, 0, -5)
# brackets
assert cross(cross(X, X), Y) == (0, 0, 0) and cross(X, cross(X, Y)) == (0, -1, 0)
print('sums: ok')
