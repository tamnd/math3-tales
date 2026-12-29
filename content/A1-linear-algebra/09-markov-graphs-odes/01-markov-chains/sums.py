"""Every number of A1 9.1 that a reader can check."""
from fractions import Fraction as F
from itertools import product

HALF = F(1, 2)
CLOCK, FOUNTAIN, BOOK = range(3)


def strike(x, stay=(HALF, HALF, HALF)):
    """One stroke of the town clock. x holds the shares of Clock, Fountain and Book Square."""
    return tuple(stay[i]*x[i]+(1-stay[i-1])*x[i-1] for i in range(3))


def after(x, n, stay=(HALF, HALF, HALF)):
    for _ in range(n):
        x = strike(x, stay)
    return x


START = (F(1), F(0), F(0))
# the first lines of Alice
assert after(START, 1) == (HALF, HALF, 0)
assert after(START, 2) == (F(1, 4), HALF, F(1, 4))
assert after(START, 3) == (F(1, 4), F(3, 8), F(3, 8))
assert after(START, 4) == (F(5, 16), F(5, 16), F(6, 16))
assert after(START, 5) == (F(11, 32), F(10, 32), F(11, 32))
# the tree of Oliver: eleven at night to eight in the morning are ten tosses
assert len([23, 0, 1, 2, 3, 4, 5, 6, 7, 8]) == 10 and 2**10 == 1024 and 2**20 == 1048576
ends = [0, 0, 0]
for way in product((0, 1), repeat=10):
    ends[sum(way) % 3] += 1
assert ends == [341, 341, 342]
assert after(START, 10) == tuple(F(n, 1024) for n in ends)
# Monday at eight to Saturday at noon
assert 5*24+4 == 124 and 7*24 == 168 and 365*24 == 8760
# wherever he starts, the largest error of the three shares is halved with each toss, or nearly
for s in range(3):
    x = tuple(F(int(i == s)) for i in range(3))
    for n in range(1, 125):
        x = strike(x)
        assert max(abs(v-F(1, 3)) for v in x) <= F(2, 3)/2**n
    assert max(abs(v-F(1, 3)) for v in x) < F(1, 10**37)
# after ten tosses the start has nearly gone
for a, b in zip(after((1, 0, 0), 10), after((0, 1, 0), 10), strict=True):
    assert abs(a-b) <= F(1, 1024)
# the steady state of the play: shares in the ratio 1/(1 - stay)
quarter = F(1, 4)
goal = (HALF, F(3, 4), HALF)
assert strike((quarter, HALF, quarter), goal) == (quarter, HALF, quarter)
x = tuple(float(v) for v in after((1, 0, 0), 30, tuple(float(g) for g in goal)))
assert abs(x[1]-.5) < .001
# puzzle 1 and puzzle 2
assert after((F(0), F(1), F(0)), 2) == (F(1, 4), F(1, 4), HALF)
two = [1, 0]
for _ in range(1000):
    two = two[::-1]
assert two == [1, 0]
# puzzle 4 and the card: the letters of Markov
vowels, pairs = 8638, 1104
p1, p0 = pairs/vowels, (vowels-pairs)/(20000-vowels)
assert round(p1, 3) == .128 and round(p0, 3) == .663 and round(vowels/20000, 3) == .432
assert round(.663/(.663+1-.128), 3) == .432
v = 1.0
for _ in range(12):
    v = .128*v+.663*(1-v)
assert round(v, 3) == .432
