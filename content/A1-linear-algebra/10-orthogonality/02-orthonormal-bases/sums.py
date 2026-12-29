"""Every number of A1 10.2 that a reader can check."""
from math import cos, hypot, isclose, radians, sin, sqrt

near = lambda p, q: all(isclose(a, b, abs_tol=1e-9) for a, b in zip(p, q, strict=True))
dot = lambda u, v: sum(a*b for a, b in zip(u, v, strict=True))
mix = lambda a, u, b, v: tuple(a*x+b*y for x, y in zip(u, v, strict=True))
FAST, SLIPPED, MENDED = (.6, .8), (1, 0), (.8, -.6)

# with the strip that has slipped
p = mix(3, SLIPPED, 4, FAST)
assert near(p, (5.4, 3.2)) and round(hypot(*p), 2) == 6.28 and round(hypot(*p)-5, 2) == 1.28
assert isclose(dot(p, SLIPPED), 5.4) and isclose(dot(p, FAST), 5.8) and isclose(dot(SLIPPED, FAST), .6)
assert near(mix(5.4, SLIPPED, 5.8, FAST), (8.88, 4.64))      # the shadows are not the steps

# square strips
q = mix(3, MENDED, 4, FAST)
assert near(q, (4.8, 1.4)) and isclose(hypot(*q), 5) and near((dot(q, MENDED), dot(q, FAST)), (3, 4))
assert isclose(dot(MENDED, MENDED), 1) and isclose(dot(FAST, FAST), 1) and isclose(dot(MENDED, FAST), 0, abs_tol=1e-12)
assert near(mix(3, (-.8, .6), 4, FAST), (0, 5))             # the other place that the cable allows
assert 3**2+4**2 == 5**2

# the stool of Eleanor, on a tile at (2, 1), and the lamp at (1, 7)
assert near((dot((2, 1), MENDED), dot((2, 1), FAST)), (1, 2)) and near(mix(1, MENDED, 2, FAST), (2, 1))
# the same place in the basis that is not square: the shadows 2 and 2 give another place
assert near((dot((2, 1), SLIPPED), dot((2, 1), FAST)), (2, 2)) and near(mix(2, SLIPPED, 2, FAST), (3.2, 1.6))

# puzzles
assert near((dot((1, 7), MENDED), dot((1, 7), FAST)), (-3.4, 6.2)) and isclose(3.4**2+6.2**2, 1+49)
u, v = (1, 1), (1, -1)
assert dot(u, v) == 0 and dot(u, u) == 2 == dot(v, v)
c = (dot((5, 1), u)/2, dot((5, 1), v)/2)
assert c == (3, 2) and mix(3, u, 2, v) == (5, 1)
assert hypot(5, 12) == 13

# the play: the angle between the strips, in whole degrees; the cable is 5 only at a right angle
for d in range(-170, 171):
    a = radians(d)
    if isclose(sqrt(25+24*cos(a)), 5, abs_tol=.004): assert abs(d) == 90
assert isclose(sin(radians(90)), 1)
