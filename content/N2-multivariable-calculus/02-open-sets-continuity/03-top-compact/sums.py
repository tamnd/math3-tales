"""Checks each number of N2 2.3: the hundred holes in the cheese, the six cuts, the puzzles and the goats of the play."""
from fractions import Fraction as F
from math import cos, hypot, pi, sin, sqrt


def goat(k):
    """The place of sound k in metres from the post: sixty thistles, and then in turn the post and the hay rack."""
    if k <= 60:
        r, a = 95*sqrt(k*0.7548777 % 1), 2*pi*(k*0.5698403 % 1)
        return 125+r*cos(a), 130+r*sin(a)
    j = F(k-59, 2) if k % 2 else F(k-60, 2)
    return (-120/j, -160/j) if k % 2 else (200-80/j, -100+60/j)


NOON = [goat(k) for k in range(1, 101)]
assert all(hypot(*p) < 300 for p in NOON)


def count(keep): return sum(1 for p in NOON if keep(*p))


assert [count(lambda x, y: x > 0 < y), count(lambda x, y: x < 0 < y), count(lambda x, y: x < 0 > y), count(lambda x, y: x > 0 > y)] == [60, 0, 20, 20]
assert goat(61) == (-120, -160) and goat(63) == (-60, -80) and goat(62) == (120, -40)
assert 100/50 == 2 and 60*60/50 == 72  # fifty sounds in an hour: noon is sound 100, and 72 minutes after ten is 11:12

# the six cuts: the piece at the post, its side in metres and in centimetres on the cheese, the holes until noon
rows = []
for cut in range(1, 7):
    side = F(600, 2**cut)
    rows.append((float(side), sum(1 for x, y in NOON if -side < x < 0 and -side < y < 0)))
assert rows == [(300, 20), (150, 19), (75, 18), (37.5, 16), (18.75, 12), (9.375, 3)]
assert round(9.375/20, 2) == 0.47 and round(9.375*sqrt(2), 1) == 13.3  # one centimetre is twenty metres
assert all(-9.375 < v < 0 for k in (101, 103, 105) for v in goat(k))
assert min(n for n in range(1, 30) if 600/2**n*sqrt(2) < 1) == 10  # ten cuts for a pace

# the puzzles
assert all(hypot(k, 1/k) < hypot(k+1, 1/(k+1)) for k in range(1, 50))
assert 4*(F(1, 4)) == 1 and 100/4 == 25

# the play: three goats in a square from -1 to 1, with the holes in the quarters after 100, 1000 and 10000 sounds
def blob(k, x, y, r): return x+r*sqrt(k*0.7548777 % 1)*cos(2*pi*(k*0.5698403 % 1)), y+r*sqrt(k*0.7548777 % 1)*sin(2*pi*(k*0.5698403 % 1))  # noqa: E302


def one(k):
    if k <= 60:
        return blob(k, .5, .5, .4)
    j = (k-60+k % 2)/2
    return (-.4/j, -.53/j) if k % 2 else (.67-.27/j, -.33+.2/j)


def two(k):
    if k <= 60:
        return blob(k, .5, -.5, .4)
    if k <= 600:
        return blob(k, -.75, .75, .2)
    n = k-600
    return -.36+.3/sqrt(n)*cos(n), .3+.25/sqrt(n)*sin(n)


def three(k): return 2*(k*0.7548777 % 1)-1, 2*(k*0.5698403 % 1)-1


def quarters(f, n):
    c = [0, 0, 0, 0]
    for k in range(1, n+1):
        x, y = f(k)
        c[(2 if y < 0 else 0)+(1 if x > 0 else 0)] += 1
    return c


assert quarters(one, 100) == [0, 60, 20, 20] and quarters(one, 10000) == [0, 60, 4970, 4970]
assert quarters(two, 100) == [40, 0, 0, 60] and quarters(two, 10000) == [9940, 0, 0, 60]
assert all(2400 < c < 2600 for c in quarters(three, 10000))
print('N2 2.3: all numbers are right')
