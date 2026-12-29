"""The numbers of T1 8.4: nuts that fill a square and a triangle, the stairs of the door, and the second field for 61."""
from math import isqrt, sqrt


def tri(n): return n*(n+1)//2


def cross(d, a, b): return a[0]*b[0]+d*a[1]*b[1], a[0]*b[1]+a[1]*b[0]


def square(n): return isqrt(n)**2 == n


# the boxes: both full
BOTH = [(n, isqrt(tri(n)), tri(n)) for n in range(1, 2000) if square(tri(n))]
assert BOTH == [(1, 1, 1), (8, 6, 36), (49, 35, 1225), (288, 204, 41616), (1681, 1189, 1413721)]
assert tri(22) == 253 and 15**2 == 225 and 253-225 == 28 and tri(9) == 45 and 48-9+1 == 40 and tri(13) == 91 and 91-81 == 10
# eight triangles and one tile
assert all(8*tri(n)+1 == (2*n+1)**2 for n in range(1000)) and 8*36+1 == 289 == 17**2 and 2*12**2 == 288 and 8*6+1 == 49 == 7**2
assert all((2*n+1)**2 == 2*(2*m)**2+1 for n, m, _ in BOTH) and [(2*n+1, 2*m) for n, m, _ in BOTH[:4]] == [(3, 2), (17, 12), (99, 70), (577, 408)]
assert (99-1)//2 == 49 and 70//2 == 35 and 35*35 == 1225 and (17-1)//2 == 8 and 12//2 == 6 and 49*50//2 == 1225
# down the stairs: cross with 3 and minus 2
DOWN = (3, -2)
assert cross(2, (99, 70), DOWN) == (17, 12) and cross(2, (17, 12), DOWN) == (3, 2) and cross(2, (3, 2), DOWN) == (1, 0)
assert 3*99-4*70 == 17 and 3*70-2*99 == 12 and 297-280 == 17 and 210-198 == 12
r = sqrt(2)
assert [round(x+y*r, 2) for x, y in ((1, 0), (3, 2), (17, 12), (99, 70))] == [1, 5.83, 33.97, 197.99]
# nothing between the steps, for many d: every answer is a power of the first
for d in (2, 3, 5, 6, 7, 8, 10, 11, 12, 14, 15):
    A = [(isqrt(d*y*y+1), y) for y in range(1, 60000) if square(d*y*y+1)]
    p = A[0]
    for a in A:
        assert a == p; p = cross(d, p, A[0])
# sixty-one: the second field
S = (1766319049, 226153980)
assert cross(61, S, S) == (6239765965720528801, 798920165762330040) and 6239765965720528801**2 == 61*798920165762330040**2+1
assert round(6239765965720528801/9.4607e15) == 660
# puzzles: three fields, and a short cut 6 times the last minus the one before
assert [cross(3, (2, 1), a) for a in ((2, 1), (7, 4), (26, 15))] == [(7, 4), (26, 15), (97, 56)]
assert 6*17-3 == 99 and 6*99-17 == 577 and 6*577-99 == 3363 and 6*70-12 == 408 and 6*408-70 == 2378 and 3363**2 == 2*2378**2+1
assert tri(1681) == 1413721 == 1189**2 and 3363 == 2*1681+1 and 2378 == 2*1189


# card: 990 to 992
def least(d):
    a0 = isqrt(d); m, q, a = 0, 1, a0; p0, q0, p, s = 1, 0, a0, 1
    while p*p-d*s*s != 1:
        m = a*q-m; q = (d-m*m)//q; a = (a0+m)//q; p0, q0, p, s = p, s, a*p+p0, a*s+q0
    return p, s


assert least(990) == (881, 28) and least(992) == (63, 2) and least(991) == (379516400906811930638014896080, 12055735790331359447442538767)
assert len(str(least(991)[0])) == 30 and least(2) == (3, 2) and least(61) == S
print('T1 8.4 ok')
