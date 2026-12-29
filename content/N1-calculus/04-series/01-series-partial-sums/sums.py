"""Every number of N1 4.1 that a reader can check. Steps by halves, what is missing, and three stakes."""
from fractions import Fraction as F
from itertools import accumulate

half = [F(1, 2**k) for k in range(40)]                                        # the steps of the master in metres, from the top
out = list(accumulate(half))
assert [float(round(100*x, 2)) for x in half[:9]] == [100, 50, 25, 12.5, 6.25, 3.12, 1.56, .78, .39]      # 3.125 is written 3.13
assert [float(round(100*x, 3)) for x in out[:9]] == [100, 150, 175, 187.5, 193.75, 196.875, 198.438, 199.219, 199.609]
assert all(2-s == a for s, a in zip(out, half, strict=True))                  # missing = the last step
assert all(2-s == F(1, 2**n) for n, s in enumerate(out))
assert .3 < float(100*(2-out[8])) < .5                                        # "half a centimetre. No, less"


def stone(near):
    return next(n for n, s in enumerate(out, 1) if 2-s < near)


assert stone(F(1, 100)) == 8 and stone(F(1, 10000)) == 15
third = [F(1, 3**k) for k in range(30)]
places = list(accumulate(third))
assert [float(round(x, 2)) for x in places[:4]] == [1, 1.33, 1.44, 1.48]
assert all(F(3, 2)-s == a/2 for s, a in zip(places, third, strict=True))
for r in (F(1, 2), F(1, 3), F(2, 3), F(3, 4), F(1, 10), F(-1, 2)):            # the formula of the secret
    s = list(accumulate(r**k for k in range(60)))
    assert all(v == (1-r**n)/(1-r) for n, v in enumerate(s, 1)) and abs(s[-1]-1/(1-r)) < 1e-6
assert [1/(1-r) for r in (F(1, 3), F(1, 2), F(2, 3), F(3, 4))] == [F(3, 2), 2, 3, 4]      # the play
# the puzzles
assert F(9, 10)/(1-F(1, 10)) == 1
assert sum(half[1:]) == 1-half[-1] and 1-sum(half[1:4]) == F(1, 8) == half[3]
tot = [F(n, n+1) for n in range(0, 50)]
assert all(b-a == F(1, n*(n+1)) for n, (a, b) in enumerate(zip(tot, tot[1:], strict=False), 1))
assert [b-a for a, b in zip(tot[:4], tot[1:5], strict=True)] == [F(1, 2), F(1, 6), F(1, 12), F(1, 20)]
# the stakes
stakes = [65536, 32768, 16384]
assert sum(stakes)+stakes[-1] == 131072 and all(a == 2*b for a, b in zip(stakes, stakes[1:], strict=False))
assert 3276*10 == 32760 and 0 < 32768-32760 < 10
# the bridge: nine stones of five centimetres, a gap of five metres, ninety stones to the other bank
assert 90*5 == 450
# the card about Archimedes
q = [F(1, 4**k) for k in range(20)]
assert all(s+a/3 == F(4, 3) for s, a in zip(accumulate(q), q, strict=True))
