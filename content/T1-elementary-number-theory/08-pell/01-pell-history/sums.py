"""The numbers of T1 8.1: a square field that is one square metre larger than some equal square fields."""
from math import isqrt, sqrt


def least(d, top):
    """The smallest small side y up to top for which d fields and one metre make a square, with the large side."""
    return next(((isqrt(d*y*y+1), y) for y in range(1, top+1) if isqrt(d*y*y+1)**2 == d*y*y+1), None)


# Oliver's table in the sand
assert {d: least(d, 60) for d in range(2, 9)} == {2: (3, 2), 3: (2, 1), 4: None, 5: (9, 4), 6: (5, 2), 7: (8, 3), 8: (3, 1)}
assert 2*4+1 == 9 and 5*16+1 == 81 and 7*9+1 == 64 and 6*4+1 == 25 and 8+1 == 9 and 3+1 == 4
# four fields, nine fields: a square again, and the next square is too far away
assert all(least(d, 5000) is None for d in (4, 9, 16, 25, 36, 49))
assert all((n+1)**2-n**2 == 2*n+1 >= 3 for n in range(1, 500)) and [4*y*y for y in (1, 2, 3)] == [4, 16, 36]
# the neighbours of 61
assert least(60, 10) == (31, 4) and 31*31 == 961 == 60*16+1 and least(62, 10) == (63, 8) and 63*63 == 3969 == 62*64+1
# the bet of Oliver: six
assert 61*36+1 == 2197 == 13**3 and 46*46 == 2116 and 47*47 == 2209 and 13*13*13 == 2197
# the afternoon: small sides up to forty, and no miss smaller than three
near = {y: min((x*x-61*y*y for x in (isqrt(61*y*y), isqrt(61*y*y)+1)), key=abs) for y in range(1, 41)}
assert [y for y in near if abs(near[y]) < 6] == [1, 5, 21] and (near[1], near[5], near[21]) == (3, -4, -5)
assert 8*8 == 61+3 and 39*39 == 1521 == 61*25-4 and 164*164 == 26896 == 61*441-5
assert least(61, 100000) is None
# the farm: sixty-one fields with a side of twenty metres
assert 61*20*20 == 24400 and 156**2 < 24400 < 157**2
# the secret: the two sides are almost the root
for d, (x, y) in {2: (3, 2), 7: (8, 3), 60: (31, 4)}.items():
    assert x*x-d*y*y == 1 and abs((x/y-sqrt(d))-1/(y*(x+y*sqrt(d)))) < 1e-12
assert round(31/4, 3) == 7.75 and round(sqrt(60), 3) == 7.746 and round(1/(4*(31+4*sqrt(60))), 3) == .004
# puzzles
assert least(10, 20) == (19, 6) and least(12, 20) == (7, 2) and least(15, 20) == (4, 1) and least(35, 9) == (6, 1) and least(24, 9) == (5, 1)
assert all(least(n*n-1, 2) == (n, 1) for n in range(2, 40)) and least(13, 200) == (649, 180)
print('T1 8.1 ok')
