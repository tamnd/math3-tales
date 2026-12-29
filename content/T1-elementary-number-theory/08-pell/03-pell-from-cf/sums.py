"""The numbers of T1 8.3: the towers of the roots of 7, 13 and 61, floor by floor, and how large the field is."""
from math import isqrt, sqrt


def tower(d, n):
    """The first n floors of the root of d: floor, x, y, miss."""
    a0 = isqrt(d); m, q, a = 0, 1, a0
    p0, q0, p, r = 1, 0, a0, 1
    out = [(a0, p, r, p*p-d*r*r)]
    while len(out) < n:
        m = a*q-m; q = (d-m*m)//q; a = (a0+m)//q
        p0, q0, p, r = p, r, a*p+p0, a*r+q0
        out.append((a, p, r, p*p-d*r*r))
    return out


def least(d):
    y = 1
    while isqrt(d*y*y+1)**2 != d*y*y+1: y += 1
    return isqrt(d*y*y+1), y


# seven: the answer stands on floor 4, just before the double number
T = tower(7, 5)
assert [f[0] for f in T] == [2, 1, 1, 1, 4] and [f[1:3] for f in T] == [(2, 1), (3, 1), (5, 2), (8, 3), (37, 14)] and [f[3] for f in T] == [-3, 2, -3, 1, -3]
assert 64 == 7*9+1 and 5+3 == 8 and 2+1 == 3
# thirteen: once round is one too few, twice round is one too many
T = tower(13, 11)
assert [f[0] for f in T] == [3, 1, 1, 1, 1, 6, 1, 1, 1, 1, 6]
assert [f[1:3] for f in T[:10]] == [(3, 1), (4, 1), (7, 2), (11, 3), (18, 5), (119, 33), (137, 38), (256, 71), (393, 109), (649, 180)]
assert [f[3] for f in T[:10]] == [-4, 3, -3, 4, -1, 4, -3, 3, -4, 1] and 18*18 == 324 and 13*25 == 325
assert 6*18+11 == 119 and 6*5+3 == 33 and 649**2 == 421201 == 13*180**2+1 and 180**2 == 32400 and 13*32400 == 421200
# sixty-one
T = tower(61, 24)
assert [f[0] for f in T] == [7, 1, 4, 3, 1, 2, 2, 1, 3, 4, 1, 14, 1, 4, 3, 1, 2, 2, 1, 3, 4, 1, 14, 1]
assert T[10][1:] == (29718, 3805, -1) and T[21][1:] == (1766319049, 226153980, 1) and T[11][1:3] == (440131, 56353)
assert 14*29718+24079 == 440131 and all((f[3] < 0) == (i % 2 == 0) for i, f in enumerate(T))
assert [f[1:3] for f in T[:4]] == [(7, 1), (8, 1), (39, 5), (125, 16)]
X, Y = 1766319049, 226153980
assert X*X == 3119882982860264401 and 61*Y*Y == X*X-1 and [f[3] for f in T].index(1) == 21
# the rule: the first +1 of the tower is the least answer, and it stands before a double number
for d in range(2, 60):
    if isqrt(d)**2 == d: continue
    T = tower(d, 60); i = [f[3] for f in T].index(1)
    assert T[i][1:3] == least(d) and T[i+1][0] == 2*isqrt(d)
    k = next(j for j in range(1, 60) if T[j][0] == 2*isqrt(d))
    assert i+1 == (k if k % 2 == 0 else 2*k)
# how large it is, in kilometres
km = X/1000
assert int(km) == 1766319 and round(km/384400, 1) == 4.6 and km > 1391000 and round(km/1391000, 2) == 1.27
assert 40000 < km and km/40000 > 44 and round(km/5/24/365) == 40
w = 1/(X+Y*sqrt(61))
assert round((X+Y*sqrt(61))/1000) == 3532638 and 2.8e-10 < w < 2.9e-10
# puzzles
assert least(3) == (2, 1) and tower(3, 3)[2][0] == 2
assert [f[1:] for f in tower(19, 6)][-1] == (170, 39, 1) and [f[0] for f in tower(19, 7)] == [4, 2, 1, 3, 1, 2, 8]
assert [f[1:3] for f in tower(19, 6)] == [(4, 1), (9, 2), (13, 3), (48, 11), (61, 14), (170, 39)] and 170**2 == 28900 == 19*39**2+1
assert [f[0] for f in tower(29, 6)] == [5, 2, 1, 1, 2, 10] and tower(29, 10)[4][3] == -1 and tower(29, 10)[9][1:] == (9801, 1820, 1)
# cards
assert 32188120829134849**2 == 313*1819380158564160**2+1
print('T1 8.3 ok')
