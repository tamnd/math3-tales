"""The numbers of N2 3.1. A length is 100 metres, places are (east, north) from stone two, times are seconds after half past two."""
from fractions import Fraction as F
from math import hypot, isclose, sqrt

CORNERS = [(0, 0), (8, 4), (0, 8), (8, 12), (0, 16)]
LEG, WALK = 900, 900                                 # metres of a leg, seconds for a leg


def part(tau): return 3*tau**2-2*tau**3              # the part of the leg that is done after the part tau of the time


def where(t):
    """The place of the mule in lengths."""
    i = min(3, int(t//WALK)); q = part(t/WALK-i); (a, b), (c, d) = CORNERS[i:i+2]
    return a+q*(c-a), b+q*(d-b)


def speed(t):
    """Metres in a second along the path."""
    i = min(3, int(t//WALK)); tau = t/WALK-i
    return 6*tau*(1-tau)*LEG/WALK


def clock(hours, minutes): return (hours*60+minutes-150)*60


# a leg is the step (8, 4, 1), and its length is 9
assert hypot(8, 4, 1) == 9 and all(abs(c-a) == 8 and d-b == 4 for (a, b), (c, d) in zip(CORNERS, CORNERS[1:], strict=False))
assert 1310+4*100 == 1710

# what Barsev knows, and what Oliver makes of it
assert where(clock(2, 45)) == (8, 4) and where(clock(3, 15)) == (8, 12) and where(clock(3, 0)) == (0, 8)
MID = ((8+8)/2, (4+12)/2)
assert MID == (8, 8) and MID[0]-where(clock(3, 0))[0] == 8 and MID[1] == where(clock(3, 0))[1]   # 800 metres to the west, at the same height
assert 12-8 == 8-4 == 4                              # larch, Oliver's place and flat stone: 400 metres each

# the drops: one in ten seconds, 90 on a leg
drops = [part(F(k, 90))*LEG for k in range(91)]
gaps = [float(b-a) for a, b in zip(drops, drops[1:], strict=False)]
assert round(gaps[0], 2) == 0.33 and round(max(gaps), 1) == 15.0 and gaps[0] == min(gaps) and isclose(gaps[0], gaps[-1])
assert WALK/90 == 10 and 3*60/10 == 18
piece = [round(float(drops[18*(k+1)]-drops[18*k])) for k in range(5)]
assert piece == [94, 223, 266, 223, 94] and sum(piece) == 900
assert LEG/15 == 60 and 3*60 == 180                  # Oliver: 60 metres in a minute, 180 in three
assert sum(g < 1 for g in gaps[:45]) == 2 and round(float(drops[6]), 1) == 11.5
# fastest in the middle of the leg
assert speed(450) == 1.5 and 1.5*3.6 == 5.4 and LEG/WALK*3.6 == 3.6

# Oliver runs to the nearest place of the third leg and is beside her for a while
u = (8/sqrt(80), 4/sqrt(80)); s = 8*u[0]
near = (s*u[0], 8+s*u[1])
assert isclose(near[0], 6.4) and isclose(near[1], 11.2) and round(100*hypot(8-near[0], 8-near[1])) == 358
lo, hi = 0.0, 1.0
for _ in range(60):
    m = (lo+hi)/2
    if part(m) < .8: lo = m
    else: hi = m
assert round(15*lo) == 11 and round(speed(1800+900*lo), 1) == 1.2

# the arrow at the corner without a name: lengths in a quarter of an hour, before and after
before, after = (F(-8), F(4)), (F(8), F(4))
assert before[0] < 0 < after[0] and before[0]/before[1] == -2 and after[0]/after[1] == 2
for d in range(1, 450):                              # it shrinks and points up-left, then it grows and points up-right
    (x, y), (p, q), (r, z) = where(1800-d), where(1800), where(1800+d)
    assert x > p < r and y < q < z and isclose((p-x)/(q-y), -2) and isclose((r-p)/(z-q), 2)
for minute, v in ((1, .37), (2, .69), (3, .96)): assert round(speed(1800+60*minute), 2) == v == round(speed(1800-60*minute), 2)
assert speed(1800) == 0
assert round(900*float(part(F(1, 60))), 2) == 0.74   # quarter of a minute after the corner

# the secret: (t^2, t^3)
def gam(t): return t*t, t**3
h = 1e-6
for t in (-1, -.5, 0, .5, 1):
    d = [(a-b)/(2*h) for a, b in zip(gam(t+h), gam(t-h), strict=True)]
    assert isclose(d[0], 2*t, abs_tol=1e-5) and isclose(d[1], 3*t*t, abs_tol=1e-5)

# the puzzles
# 1: (3t, 4t) kilometres in t hours, speed 5
assert hypot(3, 4) == 5
# 2: (t, t^2) and (t^3, t^6): the same picture, the second has speed 0 at t = 0
assert all(isclose((t**3)**2, t**6) for t in (-1.5, -.3, 0, .7))
# 3: (t^2-4t, 2t-8 ... ) the snowball that stands still once
def ball(t): return t*t-6*t, 2*t*t-12*t
assert (2*3-6, 4*3-12) == (0, 0) and ball(0) == (0, 0) == ball(6) and ball(3) == (-9, -18)

# the zigzag on paper, nine centimetres a leg, after 3, 6, 9 and 12 minutes
assert [round(float(part(F(k, 5)))*9, 1) for k in range(1, 5)] == [0.9, 3.2, 5.8, 8.1]

# the play: steps of a quarter of a minute
ts = range(0, 3601, 15)
assert [t for t in ts if hypot(where(t)[0]-0, where(t)[1]-8)*100 < 3.5] == [1770, 1785, 1800, 1815, 1830]
assert [t for t in ts if 1800 <= t <= 2700 and round(speed(t), 2) == 1.5] == [2235, 2250, 2265]
slow = [t for t in ts if speed(t) < .1]
assert sorted({round(t/900)*15 for t in slow}) == [0, 15, 30, 45, 60] and all(min(t % 900, 900-t % 900) <= 15 for t in slow)
assert min(hypot(where(t)[0]-8, where(t)[1]-8) for t in ts)*100 > 357
print('N2 3.1: all numbers are right')
