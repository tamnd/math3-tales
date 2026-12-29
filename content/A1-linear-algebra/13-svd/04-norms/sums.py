"""The numbers of A1 13.4: the mistakes of two machines in pages, the worst spoke of each, and gate 88.

A page is a thousandth of a hand. The first number goes to the right and the second goes up.
"""
from math import acos, cos, degrees, hypot, isclose, log10, pi, radians, sin, sqrt

FIRST, SECOND = ((6, 0), (0, 6)), ((4, 4), (4, 4))
ROOM = 7                                     # pages of air beside the bolt


def go(m, p):
    return tuple(sum(a*b for a, b in zip(r, p, strict=True)) for r in m)


def mul(m, n):
    return tuple(tuple(sum(m[i][k]*n[k][j] for k in range(2)) for j in range(2)) for i in range(2))


def turn(f):
    c, s = cos(radians(f)), sin(radians(f))
    return ((c, -s), (s, c))


def sizes(m):
    a, b, c = sum(r[0]**2 for r in m), sum(r[0]*r[1] for r in m), sum(r[1]**2 for r in m)
    d = sqrt((a-c)**2+4*b*b)
    return sqrt((a+c+d)/2), sqrt(max(0, (a+c-d)/2))


def wrong(m, f):
    """How many pages the spoke with the angle f is out."""
    return hypot(*go(m, (cos(radians(f)), sin(radians(f)))))


def square(m):
    return sqrt(sum(a*a for r in m for a in r))


# The wheels as diagonals: three by six, and one by two.
long, short = hypot(3, 6), hypot(1, 2)
assert isclose(long, 3*sqrt(5)) and isclose(short, sqrt(5)) and isclose(long*short, 15) and isclose(long/short, 3)
# The bolt of 13.2 and 13.3 keeps the same rule: 6.71 and 2.24 pass, 6.7 and 2.2 do not.
pages = [1000*abs(a-b) for a, b in ((6.71, long), (2.24, short), (6.7, long), (2.2, short))]
print('13.2 in pages', pages)
assert max(pages[:2]) < ROOM < min(pages[2:])

# On paper the second machine is better, whichever way one looks.
assert max(map(max, SECOND)) < max(map(max, FIRST)) < ROOM
assert [wrong(FIRST, f) for f in (0, 90)] == [6, 6] and all(round(wrong(SECOND, f), 1) == 5.7 for f in (0, 90))
print('squares', square(FIRST), square(SECOND))
assert round(square(FIRST), 1) == 8.5 and square(SECOND) == 8
# But not for the worst spoke.
assert isclose(wrong(SECOND, 45), 8) and wrong(SECOND, 135) < 1e-12 and all(isclose(wrong(FIRST, f), 6) for f in range(360))
assert max(range(180), key=lambda f: wrong(SECOND, f)) == 45
assert isclose(sizes(SECOND)[0], 8) and sizes(SECOND)[1] < 1e-6 and sizes(FIRST) == (6, 6)
assert [round(x, 1) for x in go(SECOND, (cos(pi/4), sin(pi/4)))] == [5.7, 5.7]
better = 1-degrees(acos(.75))/90             # the share of the spokes at which the second machine is out by less than six
print('better for', better)
assert .5 < better < .6

# Turning does not change the size of a mistake.
whole = mul(turn(45), mul(SECOND, turn(-71.565)))
assert isclose(sizes(whole)[0], 8) and isclose(square(whole), 8)

# The gate itself.
GATE = ((3, 4), (0, 5))
assert isclose(sizes(GATE)[0], long) and isclose(square(GATE), sqrt(50)) and round(sqrt(50), 2) == 7.07 and isclose(long**2+short**2, 50)

# Gate 88: a hundredth of a hand on the far side is nearly a hand and a half on this side.
G = ((1, 1), (1, 1.01))
assert go(G, (2, 0)) == (2, 2) and all(isclose(a, b) for a, b in zip(go(G, (1, 1)), (2, 2.01), strict=True)) and round(hypot(2-1, 0-1), 2) == 1.41
s = sizes(G)
print('gate 88', s, s[0]/s[1])
assert round(s[0]/s[1]) == 402 and round(s[0], 3) == 2.005 and round(s[1], 3) == .005 and isclose(s[0]*s[1], .01)
lens = (.01/hypot(2, 2), sqrt(2)/2)
print('one part in', 1/lens[0], 'becomes one part in', 1/lens[1], 'factor', lens[1]/lens[0])
assert lens[1]/lens[0] < s[0]/s[1]
# The same brass number, and no trouble at all.
T = ((.1, 0), (0, .1))
assert isclose(.1*.1, .01) and sizes(T) == (.1, .1)

# Puzzles.
P = ((5, 5), (0, 0))
assert wrong(P, 0) == 5 and isclose(wrong(P, 90), 5) and isclose(wrong(P, 45), 5*sqrt(2)) and ROOM < 5*sqrt(2) < 7.1 and round(wrong(P, 135), 9) == 0
assert log10(1000/.001) == 6 and 10-6 == 4

# The play.
for m in (SECOND, FIRST, ((4, 4), (-4, 4)), ((3, 1), (6, 3))):
    worst = max(range(180), key=lambda f, m=m: wrong(m, f))
    print('play', m, sizes(m), worst, wrong(m, 0), wrong(m, 90))
assert round(sizes(((4, 4), (-4, 4)))[0], 2) == 5.66 and round(sizes(((3, 1), (6, 3)))[0], 1) == 7.4

# The way through the hall, in paces: thirteen legs, tip to tail.
LEGS = [(900, 14), (-820, 10), (860, 12), (-900, 13), (840, 9), (-860, 12), (880, 14), (-900, 11), (850, 12), (-830, 13), (860, 9), (-860, 11), (-20, 0)]
print('walk', sum(hypot(*p) for p in LEGS), 'end', tuple(map(sum, zip(*LEGS, strict=True))))
assert tuple(map(sum, zip(*LEGS, strict=True))) == (0, 140)
print('ok')
