"""Every number of A1 9.3 that a reader can check."""
from fractions import Fraction as F
from itertools import combinations

MILL, GOAT, FORT, POST = range(4)
ALL = [(MILL, GOAT), (MILL, FORT), (MILL, POST), (GOAT, POST), (FORT, POST)]
WHOLE = [(MILL, FORT), (GOAT, POST)]
HOSE = WHOLE + [(MILL, GOAT)]


def laplace(pipes, n=4):
    m = [[0]*n for _ in range(n)]
    for i, j in pipes:
        m[i][i] += 1; m[j][j] += 1; m[i][j] -= 1; m[j][i] -= 1
    return m


def times(m, u):
    return tuple(sum(a*x for a, x in zip(r, u, strict=True)) for r in m)


def hours(u, pipes, k=1):
    """In an hour a tenth of the difference runs through each pipe."""
    u = tuple(F(x) for x in u); m = laplace(pipes)
    for _ in range(k):
        u = tuple(x-F(1, 10)*d for x, d in zip(u, times(m, u), strict=True))
    return u


def unrest(u, pipes):
    return sum((u[i]-u[j])**2 for i, j in pipes)


L = laplace(ALL)
assert L == [[3, -1, -1, -1], [-1, 2, 0, -1], [-1, 0, 2, -1], [-1, -1, -1, 3]]
FULL = (80, 20, 20, 20)
assert times(L, FULL) == (180, -60, -60, -60) and times(L, (1, 1, 1, 1)) == (0, 0, 0, 0)
assert hours(FULL, ALL) == (62, 26, 26, 26) and sum(FULL) == 140 and 140/4 == 35
assert unrest(FULL, ALL) == 10800 == sum(a*b for a, b in zip(FULL, times(L, FULL), strict=True))
assert all(abs(x-35) < F(1, 100) for x in hours(FULL, ALL, 24))
# with the broken bridges: Sunday at eight in the evening to Wednesday at nine are 61 hours
assert 3*24-11 == 61
rest = hours(FULL, WHOLE, 61)
assert max(abs(x-y) for x, y in zip(rest, (50, 20, 50, 20), strict=True)) < F(1, 1000)
assert unrest((50, 20, 50, 20), WHOLE) == 0 and unrest((50, 20, 50, 20), ALL) == 3*900
# Goat and Post Island at 20 say nothing about the bridge between them
assert hours(FULL, [(MILL, FORT)], 61) == hours(FULL, WHOLE, 61)
# each other set of whole bridges that explains 50, 20, 50, 20 has Mill to Fort in it
good = []
for k in range(6):
    for s in combinations(ALL, k):
        if max(abs(x-y) for x, y in zip(hours(FULL, s, 400), (50, 20, 50, 20), strict=True)) < F(1, 100): good.append(set(s))
assert good == [{(MILL, FORT)}, set(WHOLE)]
# the hose from Mill to Goat Island, from one o'clock
now = (50, 20, 50, 20)
assert hours(now, HOSE) == (47, 23, 50, 20)
assert [float(x) for x in hours(now, HOSE, 2)] == [44.9, 25.1, 49.7, 20.3]
assert [round(float(x), 1) for x in hours(now, HOSE, 3)] == [43.4, 26.6, 49.2, 20.8]
assert hours(now, [(MILL, FORT), (MILL, GOAT)], 70)[POST] == 20
# Wednesday at one to Saturday at eleven are 70 hours
assert 2*24+22 == 70 and max(abs(x-35) for x in hours(now, HOSE, 70)) < F(3, 10)
# puzzle 1: the second hour of the whole network
assert hours(FULL, ALL, 2) == (F(256, 5), F(148, 5), F(148, 5), F(148, 5))
# puzzle 2: only one set of whole bridges brings 80, 20, 20, 20 to 40, 40, 40, 20
fit = [s for k in range(6) for s in combinations(ALL, k) if max(abs(x-y) for x, y in zip(hours(FULL, s, 200), (40, 40, 40, 20), strict=True)) < F(1, 100)]
assert fit == [((MILL, GOAT), (MILL, FORT))]
# puzzle 4: five more marks everywhere change no flow
assert times(L, tuple(x+5 for x in FULL)) == times(L, FULL)
# Mill to Goat and Fort to Post are broken, and still all flags end at 35
two = [(MILL, FORT), (MILL, POST), (GOAT, POST)]
assert max(abs(x-35) for x in hours(FULL, two, 200)) < F(1, 100)
# two pieces: the vectors that are constant on each piece give zero
assert times(laplace(WHOLE), (1, 0, 1, 0)) == (0, 0, 0, 0) == times(laplace(WHOLE), (0, 1, 0, 1))
# the play: 10, 20, 40 and 80 marks poured into the four tanks tell all pieces apart
POUR = (10, 20, 40, 80)


def pieces(pipes):
    who = list(range(4))
    for _ in range(4):
        for i, j in pipes: who[i] = who[j] = min(who[i], who[j])
    return tuple(who)


seen = {}
for k in range(6):
    for s in combinations(ALL, k):
        p = pieces(s)
        ends = tuple(F(sum(POUR[j] for j in range(4) if p[j] == p[i]), sum(q == p[i] for q in p)) for i in range(4))
        assert seen.setdefault(ends, p) == p
print('fine', len(seen), 'ways to fall into pieces')
