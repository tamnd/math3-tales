"""Every number of A1 12.4 that a reader can check."""
from math import atan2, cos, degrees, isclose, pi, sin, sqrt


def form(a, b, c): return lambda x, y: a * x * x + 2 * b * x * y + c * y * y
def times(m, v): return tuple(sum(p * q for p, q in zip(r, v, strict=True)) for r in m)


saddle, trough, bowl = form(1, 2, 1), form(1, 1, 1), form(3, 1, 3)
# the bowls of Wednesday: good along both lines of the cross, and bad along the third line
assert [saddle(x, 0) for x in (1, 2)] == [saddle(0, y) for y in (1, 2)] == [1, 4]
assert (saddle(1, 1), saddle(1, -1), saddle(-1, 1), saddle(2, -2)) == (6, -2, -2, -8)
assert times(((1, 2), (2, 1)), (1, 1)) == (3, 3) and times(((1, 2), (2, 1)), (1, -1)) == (-1, 1)
assert 2 * 40 == 80
# how much of the circle falls: from -75 to -15 degrees, so the lines are exactly in the middle of the good part
bad = [d for d in range(-90, 91) if saddle(cos(d * pi / 180), sin(d * pi / 180)) < -1e-9]
assert (bad[0], bad[-1]) == (-74, -16)
# the square: (x + 2y)^2 - 3y^2
for x in range(-4, 5):
    for y in range(-4, 5):
        assert saddle(x, y) == (x + 2 * y) ** 2 - 3 * y * y and trough(x, y) == (x + y) ** 2
        assert isclose(bowl(x, y), 3 * (x + y / 3) ** 2 + 8 / 3 * y * y) and (bowl(x, y) > 0 or x == y == 0)
        for a, b, c in ((3, 1, 3), (1, 2, 1), (4, 6, 8), (5, 2, 2)):
            assert isclose(form(a, b, c)(x, y), a * (x + b * y / a) ** 2 + (a * c - b * b) / a * y * y, abs_tol=1e-9)
assert saddle(-2, 1) == -3 and 1 * 1 - 2 * 2 == -3 and 1 * 1 - 1 * 1 == 0 and 3 * 3 - 1 * 1 == 8 == 4 * 2
assert times(((3, 1), (1, 3)), (1, 1)) == (4, 4) and times(((3, 1), (1, 3)), (1, -1)) == (2, -2) and times(((1, 1), (1, 1)), (1, -1)) == (0, 0)
# three heights are enough: at (1,0), at (0,1) and at (1,1)
for a, b, c in ((1, 2, 1), (1, 1, 1), (3, 1, 3)): assert (form(a, b, c)(1, 1) - a - c) / 2 == b

# puzzle 1
assert 4 * 9 == 36 == 6 * 6
# puzzle 2
assert form(1, 2, 5)(-2, 1) == 1 and 1 * 5 - 2 * 2 == 1 and form(2, 3, 4)(-3, 2) == -2 and 2 * 4 - 3 * 3 == -1
# puzzle 3: A^T A of a matrix with two columns
A = ((1, 0), (1, 1), (1, 2))
G = tuple(tuple(sum(r[i] * r[j] for r in A) for j in range(2)) for i in range(2))
assert G == ((3, 3), (3, 5)) and 3 * 5 - 3 * 3 == 6 and form(3, 3, 5)(1, -1) == 2 == 1 + 0 + 1
# puzzle 4: both numbers negative, a c - b^2 positive
assert -1 * -1 - 0 == 1 and form(-1, 0, -1)(1, 0) == -1

# the bowls of the play: the lines on which the marble does not come back
for (a, b, c), out, flat in (((3, 1, 3), [], []), ((1, 2, 1), [120, 135, 150], [105, 165]), ((1, 1, 1), [], [135]), ((4, 6, 8), [150], [135])):
    f = form(a, b, c)
    val = {d: round(f(cos(d * pi / 180), sin(d * pi / 180)), 9) for d in range(0, 180, 15)}
    assert [d for d, v in val.items() if v < 0] == out and [d for d, v in val.items() if v == 0] == flat, val
assert isclose(180 + degrees(atan2(-(2 - sqrt(3)), 1)), 165)
