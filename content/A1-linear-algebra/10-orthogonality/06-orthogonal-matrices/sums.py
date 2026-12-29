"""The numbers of A1 10.6. Each number in the tale, the puzzles and the play is checked here."""
from fractions import Fraction as F
from math import hypot, isclose, sqrt


def run(m, v):
    """A machine is its two hands. It takes v[0] times the first and v[1] times the second."""
    (a, c), (b, d) = m
    return a*v[0]+b*v[1], c*v[0]+d*v[1]


def number(m):
    (a, c), (b, d) = m
    return a*d-b*c


def after(m, n):
    """First n, then m."""
    return run(m, n[0]), run(m, n[1])


def dot(u, v):
    return u[0]*v[0]+u[1]*v[1]


def keeps(m):
    return dot(m[0], m[0]) == 1 and dot(m[1], m[1]) == 1 and dot(*m) == 0


bad = ((F(4, 5), F(-3, 5)), (F(1), F(1, 2)))
good = ((F(4, 5), F(-3, 5)), (F(3, 5), F(4, 5)))
mirror = ((F(4, 5), F(-3, 5)), (F(-3, 5), F(-4, 5)))
back = ((F(4, 5), F(3, 5)), (F(-3, 5), F(4, 5)))

# all three have the number 1 or -1, and only two of them keep the distances
assert number(bad) == number(good) == 1 and number(mirror) == -1
assert keeps(good) and keeps(mirror) and keeps(back) and not keeps(bad)

# the square of one metre and its diagonals under the bad machine
assert isclose(hypot(*bad[0]), 1) and round(hypot(*bad[1]), 2) == 1.12
assert run(bad, (1, 1)) == (F(9, 5), F(-1, 10)) and round(hypot(*run(bad, (1, 1))), 2) == 1.80
assert run(bad, (1, -1)) == (F(-1, 5), F(-11, 10)) and round(hypot(*run(bad, (1, -1))), 2) == 1.12
assert round(sqrt(2), 2) == 1.41

# a deep string runs one to the right for two to the back, and it would become more than a quarter longer
assert run(bad, (1, 2)) == (F(14, 5), F(2, 5)) and round(sqrt(5), 2) == 2.24 and round(hypot(2.8, .4), 2) == 2.83
assert isclose(hypot(2.8, .4)/sqrt(5), sqrt(1.6)) and 1.26 < sqrt(1.6) < 1.27

# the bad machine is a push of the rows by a half, and then the good machine
push = ((1, 0), (F(1, 2), 1))
assert after(good, push) == bad


# at the start of the push a slanted string is in danger long before a straight one
def longer(v, s):
    return hypot(v[0]+s*v[1], v[1])/hypot(*v)-1


# the width of a hand, 0.1 metres, at the end of a piano of 2.74 metres
assert longer((1, 2), .1/2.74) > .014 and longer((0, 1), .1/2.74) < .001

# the piano goes from the corner to the cross of Monday, five metres from the nail, and back
assert run(good, (3, 4)) == (F(24, 5), F(7, 5)) and hypot(4.8, 1.4) == hypot(3, 4) == 5
assert run(back, (F(24, 5), F(7, 5))) == (3, 4) and after(back, good) == ((1, 0), (0, 1))
assert 11-10 == 1

# puzzle 1
a, b, c = ((0, 1), (-1, 0)), ((1, 1), (1, -1)), ((F(3, 5), F(4, 5)), (F(4, 5), F(-3, 5)))
assert keeps(a) and number(a) == 1 and not keeps(b) and number(b) == -2 and dot(*b) == 0 and keeps(c) and number(c) == -1
assert all(dot(run(b, v), run(b, v)) == 2*dot(v, v) for v in ((1, 0), (2, 3), (-1, 4)))
# puzzle 2: three pushes make a turn, and none of them keeps the distances
row, column = ((1, 0), (F(1, 3), 1)), ((1, F(-3, 5)), (0, 1))
assert after(row, after(column, row)) == good and number(row) == number(column) == 1 and not keeps(row) and not keeps(column)
# puzzle 3
first = (F(5, 13), F(12, 13))
turn, flip = (F(-12, 13), F(5, 13)), (F(12, 13), F(-5, 13))
assert keeps((first, turn)) and keeps((first, flip)) and number((first, turn)) == 1 and number((first, flip)) == -1

# the card: 45,373 pounds are more than twenty tonnes
assert 20 < 45373*.45359237/1000 < 21
print('A1 10.6: all numbers agree')
