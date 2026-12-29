"""The numbers of A1 10.7. Each number in the tale and in the puzzles is checked here."""
from fractions import Fraction as F
from math import atan2, degrees, hypot, sqrt


def dot(u, v):
    return sum(a*b for a, b in zip(u, v, strict=True))


def less(u, v):
    return tuple(a-b for a, b in zip(u, v, strict=True))


def mirror(v, x):
    """The Householder reflection with the normal v: take the shadow on v away twice."""
    c = 2*F(dot(v, x))/dot(v, v)
    return tuple(a-c*b for a, b in zip(x, v, strict=True))


def table(v):
    return tuple(mirror(v, e) for e in ((1, 0), (0, 1)))


# the fold: (3, 4) goes to (5, 0), and the crease goes through (4, 2), one up for two forward
x, near, far = (3, 4), (5, 0), (-5, 0)
v = less(x, near)
assert v == (-2, 4) and dot(v, (4, 2)) == 0 and tuple(F(a+b, 2) for a, b in zip(x, near, strict=True)) == (4, 2)
assert dot(x, v) == 10 and dot(v, v) == 20 and mirror(v, x) == near and mirror(v, near) == x
assert table(v) == ((F(3, 5), F(4, 5)), (F(4, 5), F(-3, 5)))
assert mirror(v, (4, 2)) == (4, 2) and mirror(v, v) == (2, -4)

# the other mirror sends it backwards
w = less(x, far)
assert w == (8, 4) and mirror(w, x) == far and table(w) == ((F(-3, 5), F(-4, 5)), (F(-4, 5), F(3, 5)))
# both mirrors one after the other turn everything half round
assert all(mirror(w, mirror(v, e)) == (-e[0], -e[1]) for e in ((1, 0), (0, 1), (3, 4)))

# the high strings: five forward and a fifth up. On squared paper of 5 mm the tips are 1 mm apart
h = hypot(5, .2)
assert round(h, 3) == 5.004 and round((5-h)*5, 2) == -.02 and round(.2*5) == 1
assert round((5+h)*5) == 50
# half a millimetre at the tip: the near crease can be wrong by more than twenty degrees, the far one by half a degree
assert degrees(atan2(.5, 1)) > 20 and .5 < degrees(atan2(.5, 50)) < .6
# the high notes pass the last row: thirty metres away they are more than a metre too high
assert 30*.2/5 == 1.2

# the pencil row of the concert: two Waves, three Marches and seven Strangers
wave, march, stranger, row = (1, 1, -1, -1), (1, -1, 1, -1), (1, -1, -1, 1), (12, -8, -6, 2)
assert [F(dot(row, t), 4) for t in (wave, march, stranger)] == [2, 3, 7] and dot(wave, stranger) == dot(march, stranger) == 0
assert dot((10, -6, -4, 0), stranger) == 20

# QR with one mirror
assert mirror((8, 4), (1, 3)) == (-3, 1)
# the example of the handbook for the wrong sign
y = (1.0, 1e-9)
assert y[0]-hypot(*y) == 0.0 and y[0]+hypot(*y) == 2.0

# puzzle 1
p = (5, 12)
assert hypot(*p) == 13 and mirror((-8, 12), p) == (13, 0) and mirror((18, 12), p) == (-13, 0)
# puzzle 3: a mirror for lists with four numbers
ones, u = (1, 1, 1, 1), (3, 1, 1, 1)
assert less(ones, (-2, 0, 0, 0)) == u and mirror(u, ones) == (-2, 0, 0, 0)
assert mirror(u, march) == (0, F(-4, 3), F(2, 3), F(-4, 3)) and dot(march, ones) == 0
assert dot(mirror(u, march), mirror(u, march)) == 4 and sqrt(4) == 2
print('A1 10.7: all numbers agree')
