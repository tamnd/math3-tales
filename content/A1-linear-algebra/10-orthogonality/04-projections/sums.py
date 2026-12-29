"""Every number of A1 10.4 that a reader can check."""
from fractions import Fraction as F
from math import acos, degrees, isclose, sqrt

dot = lambda u, v: sum(a*b for a, b in zip(u, v, strict=True))
mix = lambda a, u, b, v: tuple(a*x+b*y for x, y in zip(u, v, strict=True))
far = lambda u, v: sqrt(sum((a-b)**2 for a, b in zip(u, v, strict=True)))
ONE, TWO, END = (1, 1, 0), (0, 1, 1), (2, 2, 3)      # the two beams and the end of the plank
LADDER = 1.8

# straight down
assert mix(2, ONE, 0, TWO) == (2, 2, 0) and far(END, (2, 2, 0)) == 3 and isclose(3-LADDER, 1.2)

# two shadows, added
x, y = F(dot(END, ONE), dot(ONE, ONE)), F(dot(END, TWO), dot(TWO, TWO))
wrong = mix(x, ONE, y, TWO)
assert (dot(END, ONE), dot(END, TWO), x, y) == (4, 5, 2, F(5, 2)) and wrong == (2, F(9, 2), F(5, 2))
assert round(far(END, wrong), 2) == 2.55 and round(far(END, wrong)-LADDER, 2) == .75

# the nearest place: 2x + y = 4 and x + 2y = 5
assert (dot(ONE, ONE), dot(ONE, TWO), dot(TWO, TWO)) == (2, 1, 2)
assert [(a, b) for a in range(-9, 10) for b in range(-9, 10) if 2*a+b == 4 and a+2*b == 5] == [(1, 2)]
near, ladder = mix(1, ONE, 2, TWO), (1, -1, 1)
assert near == (1, 3, 2) and mix(1, END, -1, near) == ladder and dot(ladder, ONE) == 0 == dot(ladder, TWO)
assert dot(ladder, ladder) == 3 and round(sqrt(3), 2) == 1.73 and round(LADDER-sqrt(3), 2) == .07
assert all(far(END, mix(a/10, ONE, b/10, TWO)) > sqrt(3) for a in range(-50, 51) for b in range(-50, 51) if (a, b) != (10, 20))
assert degrees(acos(1/sqrt(3))) // 1 == 54           # how steep the roof is

# the matrix P, three times over
P = ((2, 1, -1), (1, 2, 1), (-1, 1, 2))
put = lambda v: tuple(F(dot(r, v), 3) for r in P)
assert put(END) == near == put(near) and put(ONE) == ONE and put(TWO) == TWO and put(ladder) == (0, 0, 0)

# puzzles
c = F(dot((4, 3), (2, 1)), 5)
assert c == F(11, 5) and mix(c, (2, 1), 0, (0, 0)) == (F(22, 5), F(11, 5))
rest = (4-F(22, 5), 3-F(11, 5))
assert rest == (F(-2, 5), F(4, 5)) and dot(rest, (2, 1)) == 0
assert F(dot((1, 2, 6), (1, 1, 1)), 3) == 3
other = mix(3, ONE, 1, TWO)
assert other == (3, 4, 1) and far(END, other) == 3 and isclose(far(near, other)**2, 6) and mix(1, other, -1, near) == (2, 1, -1)
