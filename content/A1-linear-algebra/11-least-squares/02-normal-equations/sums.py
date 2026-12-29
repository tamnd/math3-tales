"""The numbers of A1 11.2: a lath on five elastic cords, its two balances, and the line of the five nights."""
from fractions import Fraction as F

T = range(5)
MARKS = [F(3, 2), F(9, 2), F(5), F(11, 2), F(17, 2)]


def errors(a, b, marks=MARKS):
    return [y-(a+b*t) for t, y in enumerate(marks)]


def lift(e): return sum(e)


def turn(e): return sum(t*x for t, x in enumerate(e))


def squares(e): return sum(x*x for x in e)


assert sum(MARKS) == 25 and sum(t*y for t, y in enumerate(MARKS)) == 65 and (sum(T), sum(t*t for t in T)) == (10, 30)

# Alice holds the lath level at 5: the pulls add to nought, and it turns all the same
level = errors(5, 0)
assert level == [F(-7, 2), F(-1, 2), 0, F(1, 2), F(7, 2)]
assert (lift(level), turn(level), squares(level)) == (0, 15, 25)

# at rest
rest = errors(2, F(3, 2))
assert rest == [F(-1, 2), 1, 0, -1, F(1, 2)]
assert (lift(rest), turn(rest), squares(rest)) == (0, 0, F(5, 2))
assert [2+F(3, 2)*t for t in T] == [2, F(7, 2), 5, F(13, 2), 8] and 2+F(3, 2)*12 == 20
# 5a + 10b = 25 and 10a + 30b = 65; twice the first taken from the second leaves 10b = 15
assert 5*2+10*F(3, 2) == 25 and 10*2+30*F(3, 2) == 65 and 65-2*25 == 15 and 30-2*10 == 10
# no other place of the lath has a smaller floor
assert all(squares(errors(F(a, 4), F(b, 4))) >= F(5, 2) for a in range(-20, 40) for b in range(-20, 40))
assert all(squares(errors(2+p, F(3, 2)+q)) == F(5, 2)+sum((p+q*t)**2 for t in T) for p in range(-3, 4) for q in range(-3, 4))

# the rulers of 11.1: one column of ones
assert F(10+12+11, 3) == 11

# puzzles
one = errors(3, 1)
assert one == [F(-3, 2), F(1, 2), 0, F(-1, 2), F(3, 2)] and (lift(one), turn(one), squares(one)) == (0, 5, 5)
three = errors(F(1, 2), F(5, 2), [1, 2, 6])
assert three == [F(1, 2), -1, F(1, 2)] and lift(three) == 0 == turn(three)
assert 5*10 == 10*5                                             # two coins at 5 centimetres hold one coin at 10
