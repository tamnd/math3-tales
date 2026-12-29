"""The numbers of N1 7.5: the flour book, the same book from behind, and the place where it gives no number."""
from fractions import Fraction as F
from math import isclose, sqrt

book = {0: 0, 1: 1, 2: 4, 3: 9, 4: 16}
assert all(n == t*t for t, n in book.items())                  # 8.00 to 12.00
assert book[3]-book[2] == 5                                    # from ten to eleven


def slope(t, h=F(1, 10**6)):                                   # the speed of t*t, from both sides
    return ((t+h)**2-(t-h)**2)/(2*h)


assert [slope(t) for t in range(5)] == [0, 2, 4, 6, 8]
minutes = lambda n: F(60)/slope(round(sqrt(n)))                # noqa: E731  one more sack, read at the right place
assert (minutes(4), minutes(9), minutes(16), minutes(1)) == (15, 10, F(15, 2), 30)
assert F(60)/slope(4) == F(15, 2)                              # Oliver's place: noon, sixteen sacks
assert F(60)/F(15, 2) == 8 > 5                                 # so the hour from ten to eleven would give more than eight

true = lambda n: 60*(sqrt(n+1)-sqrt(n))                        # noqa: E731
assert round(true(4), 1) == 14.2 and round(true(9), 1) == 9.7 and round(true(8), 1) == 10.3
assert all(true(n) < 10 for n in range(9, 60))                 # from nine on the sledge never waits ten minutes
assert 9*60+14+3*60 == 12*60+14                                # 9.14 and three hours

for part, seconds, hours in ((1, 3600, 1), (F(1, 100), 360, 10), (F(1, 10000), 36, 100)):
    assert isclose(3600*sqrt(part), seconds) and isclose(sqrt(part)/part, hours)

# puzzles
assert F(60, 5) == 12
assert abs(sqrt(101)-(10+1/20)) < 2e-4
g = 1.0
for _ in range(60):
    g -= (g**3+g-2.1)/(3*g*g+1)
assert 1**3+1 == 2 and 3*1**2+1 == 4 and round(g, 3) == 1.025
# the play: the other book, t^3+t
assert [t**3+t for t in (0, 1, 2)] == [0, 2, 10] and [3*t*t+1 for t in (0, 1, 2)] == [1, 4, 13]
# the card
assert round(1000/10-1000/15) == 33 and round(1000/30-1000/35) == 5
print('sums ok')
