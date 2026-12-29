"""Every number of N1 5.2 that a reader can check. The sheet of the quarrel, the three walkers and the puzzles."""
from math import cos, isclose, log2, pi, sin


def quarrel(m):
    """The height on the sheet of the quarrel, m minutes from noon."""
    return 240+10*sin(2*pi*log2(abs(m)/60))


def monday(m):
    return 240+4*(m/60)+(m/60)**2


# Oliver's walker, the soldier and the third one; each one halves the time
assert all(isclose(quarrel(60/2**k), 240, abs_tol=1e-9) for k in range(12))
assert [60/2**k for k in range(6)] == [60, 30, 15, 7.5, 3.75, 1.875]
assert all(abs(quarrel(50.45/2**k)-230) < .001 for k in range(12))
assert all(abs(quarrel(35.68/2**k)-250) < .001 for k in range(12))
assert all(round(quarrel(m/2**k)) == h for m, h in ((50, 230), (36, 250)) for k in range(12))
assert [50/2**k for k in range(4)] == [50, 25, 12.5, 6.25] and [36/2**k for k in range(4)] == [36, 18, 9, 4.5]
assert all(isclose(quarrel(-m), quarrel(m)) for m in (3, 17, 44))              # the afternoon is the morning in a mirror
# one whole swing takes half of the time that is left: 30 minutes, then 15, then 7.5
assert all(isclose(quarrel(m), quarrel(m/2), abs_tol=1e-9) for m in (59, 41, 13)) and [60-30, 30-15, 15-7.5] == [30, 15, 7.5]
assert 250-230 == 20 and 20 > 2*2                                             # two fingers do not reach over the swing
# on Monday's sheet every walker comes to 240
assert [round(monday(-60/2**k), 1) for k in range(5)] == [237, 238.2, 239.1, 239.5, 239.8]
assert all(abs(monday(s*m/2**12)-240) < .01 for m in (60, 50, 36) for s in (-1, 1))
# the wire hides 0.6 of a minute on each side
assert 1.875 > .6 and 60/2**6 > .6 > 60/2**7 and 60/2**6 == .9375
# the secret
for n in (1, 5, 40):
    assert isclose(sin(1/(1/(n*pi))), 0, abs_tol=1e-9) and isclose(sin(1/(1/(2*n*pi+pi/2))), 1)
assert [round(1/(n*pi), 3) for n in (1, 2, 3)] == [.318, .159, .106]
assert [round(1/(2*n*pi+pi/2), 3) for n in (1, 2, 3)] == [.127, .071, .049]
# the puzzles
assert all(isclose(cos(pi/(1/(2*n))), 1) and isclose(cos(pi/(1/(2*n+1))), -1) for n in (1, 2, 9))
